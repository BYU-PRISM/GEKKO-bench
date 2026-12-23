"""Run GEKKO-bench problems with any solver Gekko can reach.

  python run.py L1/afiro                                  one problem, its default solver
  python run.py L1/afiro N1/hs071 --solver 3              IPOPT
  python run.py --suite smoke --solver 1 --jobs 4         a suite with APOPT
  python run.py --set M1 --solver cbc --extension PYOMO   external solver through a Gekko extension
  python run.py --set N1 --extension EOPT                 EOPT, the engine embedded in Gekko 1.4.1 and later
  python run.py --set L4 --solver 3                       MILP scripts with integrality relaxed
  python run.py --type MINLP --max-vars 200 --solver 1 --timeout 60 --out results.csv
  python run.py --list --set X2

Results go to a CSV file: one row per problem with status, objective, reference, time and size.
Gekko is not part of this repository: pip install gekko.
"""
import argparse
import csv
import io
import json
import math
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.abspath(__file__))
CATALOG = os.path.join(ROOT, "catalog", "problems.csv")
SIZE = {"solver_variables": r"Number of state variables:\s*(-?\d+)", "solver_equations": r"Number of total equations:\s*-?\s*(\d+)",
        "solver_slacks": r"Number of slack variables:\s*-?\s*(\d+)", "degrees_of_freedom": r"Degrees of freedom\s*:\s*(-?\d+)"}


# ---------------------------------------------------------------- one problem, in its own process
def no_windows():
    """published scripts may plot, wait or open folders; none of that belongs in a benchmark"""
    import builtins
    os.environ["MPLBACKEND"] = "Agg"
    time.sleep = lambda *a, **k: None
    builtins.input = lambda *a, **k: ""
    try:
        import matplotlib
        import matplotlib.figure
        matplotlib.use("Agg")
        matplotlib.use = lambda *a, **k: None
        import matplotlib.pyplot as plt
        plt.show = plt.pause = plt.savefig = matplotlib.figure.Figure.savefig = lambda *a, **k: None
        draw = plt.plot

        def plot(*a, **k):          # a plot option that a newer matplotlib rejects must not fail the problem
            try:
                return draw(*a, **k)
            except Exception:
                return []
        plt.plot = plot
    except Exception:
        pass
    import webbrowser
    webbrowser.open = webbrowser.open_new = webbrowser.open_new_tab = lambda *a, **k: False
    if hasattr(os, "startfile"):
        os.startfile = lambda *a, **k: None
    from gekko import GEKKO
    GEKKO.open_folder = GEKKO.GUI = lambda self, *a, **k: None


def apply(m, job):
    s, e = job["solver"], job["extension"]
    if s is not None:
        m.options.SOLVER = int(s) if re.fullmatch(r"\d+", str(s)) else s
    if e:
        m.options.SOLVER_EXTENSION = int(e) if re.fullmatch(r"\d+", str(e)) else e
    for kv in job["gekko_options"]:
        k, v = kv.split("=", 1)
        setattr(m.options, k.strip().upper(), float(v) if "." in v or "e" in v.lower() else int(v))
    if job["solver_options"]:
        m.solver_options = list(job["solver_options"])


def converted(job):
    """AMPLPY and Pyomo convert the model to another format; EOPT and the built-in solvers report results the Gekko way"""
    return str(job["extension"] or "").strip().upper() in ("1", "2", "AMPL", "AMPLPY", "PYOMO")


def sizes(text):
    r = {}
    for k, p in SIZE.items():
        z = re.findall(p, text)
        if z:
            r[k] = max(int(v) for v in z) if k != "degrees_of_freedom" else int(z[-1])
    return r


def solve_translated(job, rec):
    import contextlib
    import importlib.util
    s = importlib.util.spec_from_file_location("problem", job["script"])
    k = importlib.util.module_from_spec(s)
    s.loader.exec_module(k)
    t = time.time()
    m = k.build(relax=job["relax"])
    rec["build_time"] = round(time.time() - t, 3)
    m.options.SOLVER = 1 if any(v.name.startswith("int_") for v in m._variables) else 3
    m.options.MAX_TIME = job["timeout"]
    apply(m, job)
    out, t = io.StringIO(), time.time()
    try:
        with contextlib.redirect_stdout(out):
            m.solve(disp=True)
        rec["status"] = "solved" if m.options.APPSTATUS == 1 or converted(job) else "failed"
    except Exception as e:
        rec["status"], rec["message"] = "failed", " ".join(str(e).split())[:200]
    rec["wall_time"] = round(time.time() - t, 3)
    text = out.getvalue()
    rec.update(sizes(text))
    if rec["status"] == "solved" and not math.isfinite(float(m.options.OBJFCNVAL)):
        rec["status"], rec["message"] = "failed", "objective is not a finite number"
    if rec["status"] == "solved":
        f = float(m.options.OBJFCNVAL)
        # the built-in solvers and EOPT minimize -f for a maximization; AMPLPY and Pyomo report f
        if not converted(job) and m._objectives and str(m._objectives[0]).startswith("maximize"):
            f = -f
        rec["objective"] = f + 0.0
        one = lambda v: float(v.value[0]) if hasattr(v.value, "__len__") else float(v.value)
        whole = [one(v) for v in m._variables if v.name.startswith("int_")]
        rec["integer_error"] = max((abs(v - round(v)) for v in whole), default=0.0)
        if not converted(job):
            rec["iterations"], rec["solver_time"] = m.options.ITERATIONS, m.options.SOLVETIME
        if job.get("values"):
            json.dump({"vars": [one(v) for v in m._variables]}, open(job["values"], "w"))
    elif not rec.get("message"):
        rec["message"] = " ".join(text.split()[-25:])[:200]
    m.cleanup()


def solve_native(job, rec):
    """run a published script unchanged; only the solver choice is replaced at each solve"""
    import contextlib
    import runpy
    from gekko import GEKKO
    init, solve, models, log = GEKKO.__init__, GEKKO.solve, [], []

    def new_init(self, *a, **k):
        k["remote"] = False
        init(self, *((False,) + tuple(a[1:]) if a else ()), **k)
        models.append(self)

    def new_solve(self, *a, **k):
        if len(log) >= job["max_solves"]:
            raise SystemExit(0)
        apply(self, job)
        k.update(disp=True)
        k.pop("GUI", None)
        out, t, r = io.StringIO(), time.time(), {}
        log.append(r)
        r["imode"], r["points"] = int(self.options.IMODE), len(self.time) if hasattr(self.time, "__len__") else 1
        try:
            with contextlib.redirect_stdout(out):
                solve(self, **k)
            r["ok"] = self.options.APPSTATUS == 1 or converted(job)
            r["objective"] = float(self.options.OBJFCNVAL)
        finally:
            r["time"] = time.time() - t
            r.update(sizes(out.getvalue()))
            if job.get("capture"):
                job["capture"](self, r)
    GEKKO.__init__, GEKKO.solve = new_init, new_solve
    here = os.getcwd()
    try:
        shutil.copytree(os.path.join(ROOT, "problems", "data"), here, dirs_exist_ok=True)
        with contextlib.redirect_stdout(io.StringIO()):
            sys.argv = [job["script"]]
            runpy.run_path(job["script"], run_name="__main__")
        done = True
    except SystemExit:
        done = True
    except BaseException as e:
        done, rec["message"] = False, " ".join(("%s: %s" % (type(e).__name__, e)).split())[:200]
    rec["solves"], rec["solves_ok"] = len(log), sum(1 for r in log if r.get("ok"))
    rec["status"] = "solved" if done and log and all(r.get("ok") for r in log) else "failed"
    rec["wall_time"] = round(sum(r["time"] for r in log), 3)
    if log:
        big = max(log, key=lambda r: r.get("solver_variables", 0))
        rec.update({k: big[k] for k in SIZE if k in big})
        if log[-1].get("objective") is not None:
            rec["objective"] = log[-1]["objective"]
        rec["log"] = log
    for m in models:
        try:
            m.cleanup()
        except Exception:
            pass


def worker(path):
    job = json.load(open(path))
    sys.path.insert(0, os.path.dirname(job["script"]))
    sys.setrecursionlimit(100000)
    rec = {"status": "failed"}
    try:
        no_windows()
        (solve_native if job["native"] else solve_translated)(job, rec)
    except BaseException as e:
        rec["message"] = " ".join(("%s: %s" % (type(e).__name__, e)).split())[:200]
    json.dump(rec, open(path + ".out", "w"))


# ---------------------------------------------------------------- driver
def run_one(job, python=sys.executable):
    """start a worker; on timeout stop it and the solver it started"""
    d = tempfile.mkdtemp(prefix="gkbench_")
    p = os.path.join(d, "job.json")
    json.dump(job, open(p, "w"))
    env = dict(os.environ, TMP=d, TEMP=d, TMPDIR=d, PYTHONDONTWRITEBYTECODE="1", OMP_NUM_THREADS="1")
    if job.get("apm_exe"):
        env["GEKKO_APM_EXE"] = job["apm_exe"]
    kw = {} if os.name == "nt" else {"start_new_session": True}
    q = subprocess.Popen([python, os.path.abspath(__file__), "--worker", p], cwd=d, env=env, stdin=subprocess.DEVNULL,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, **kw)
    try:
        q.wait(job["timeout"] + 15 if not job["native"] else job["timeout"])
    except subprocess.TimeoutExpired:
        if os.name == "nt":
            subprocess.run(["taskkill", "/T", "/F", "/PID", str(q.pid)], capture_output=True)
        else:
            os.killpg(q.pid, signal.SIGKILL)
        q.wait()
    try:
        rec = json.load(open(p + ".out"))
    except Exception:
        rec = {"status": "timeout", "wall_time": job["timeout"]}
    for _ in range(5):
        shutil.rmtree(d, ignore_errors=True)
        if not os.path.exists(d):
            break
        time.sleep(0.3)
    return rec


def make_job(r, o):
    ext = o.extension if str(o.extension or "0").upper() not in ("0", "GEKKO") else None
    return {"script": os.path.join(ROOT, "problems", r["script"]), "native": r["form"] == "native", "relax": r["relax"] == "1",
            "solver": o.solver, "extension": ext, "timeout": o.timeout, "gekko_options": o.option, "solver_options": o.solver_option,
            "max_solves": o.max_solves, "apm_exe": o.apm_exe}


def grade(rec, r):
    """match, better, worse; relaxed: integer variables came back fractional; expected: infeasible or unbounded as documented"""
    if r["reference_kind"] in ("infeasible", "unbounded"):
        no = rec["status"] == "failed" and ("Not Found" in rec.get("message", "") or r["reference_kind"] in rec.get("message", ""))
        return "expected" if no else "unexpected" if rec["status"] == "solved" else ""
    if rec["status"] != "solved" or not r["reference"] or "objective" not in rec:
        return ""
    if rec.get("integer_error", 0) > 1e-4:
        return "relaxed"
    f, z = rec["objective"], float(r["reference"])
    d = (f - z) * (-1 if r["sense"] == "max" else 1)
    t = 1e-4 * max(0.1, abs(z))
    return "match" if abs(d) <= t else "worse" if d > 0 else "better"


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("problems", nargs="*", help="SET/name")
    a.add_argument("--worker", help=argparse.SUPPRESS)
    a.add_argument("--set", action="append", default=[], help="benchmark set, repeatable")
    a.add_argument("--suite", help="smoke, core or full (suites/*.txt)")
    a.add_argument("--type", action="append", default=[], help="LP, QP, MILP, MIQP, NLP, MINLP")
    a.add_argument("--max-vars", type=int)
    a.add_argument("--solver", help="0-4, or a solver name when an extension is used")
    a.add_argument("--extension", help="m.options.SOLVER_EXTENSION: AMPLPY, PYOMO, EOPT, ...")
    a.add_argument("--option", action="append", default=[], metavar="NAME=VALUE", help="any m.options setting, e.g. MAX_ITER=1000")
    a.add_argument("--solver-option", action="append", default=[], metavar="'name value'", help="entry of m.solver_options")
    a.add_argument("--apm-exe", help="another local apm executable (GEKKO_APM_EXE; needs a Gekko that supports it)")
    a.add_argument("--timeout", type=float, default=60)
    a.add_argument("--jobs", type=int, default=1)
    a.add_argument("--max-solves", type=int, default=40, help="limit for native scripts that solve in a loop")
    a.add_argument("--out", default="results.csv")
    a.add_argument("--list", action="store_true")
    o = a.parse_args()
    if o.worker:
        return worker(o.worker)
    rows = list(csv.DictReader(open(CATALOG, encoding="utf-8")))
    key = lambda r: r["set"] + "/" + r["name"]
    if o.suite:
        want = set(open(os.path.join(ROOT, "suites", o.suite + ".txt")).read().split())
        rows = [r for r in rows if key(r) in want]
    if o.problems:
        bad = set(o.problems) - {key(r) for r in rows}
        if bad:
            sys.exit("not in the catalog: " + ", ".join(sorted(bad)))
        rows = [r for r in rows if key(r) in o.problems]
    if o.set:
        rows = [r for r in rows if r["set"] in o.set]
    if o.type:
        rows = [r for r in rows if r["type"] in o.type]
    if o.max_vars:
        rows = [r for r in rows if r["solver_variables"] and int(r["solver_variables"]) <= o.max_vars]
    if not (o.problems or o.set or o.suite or o.type or o.max_vars):
        a.print_help()
        return
    if o.list:
        for r in rows:
            print("%-40s %-6s %6s vars %6s eqs  %s" % (key(r), r["type"], r["solver_variables"], r["solver_equations"], r["application"]))
        return
    cols = ["problem", "type", "solver", "extension", "status", "objective", "reference", "compared", "wall_time", "solver_time",
            "iterations", "solver_variables", "solver_equations", "solver_slacks", "degrees_of_freedom", "solves", "solves_ok", "message"]
    with open(o.out, "w", newline="", encoding="utf-8") as f, ThreadPoolExecutor(o.jobs) as pool:
        w = csv.DictWriter(f, cols, extrasaction="ignore")
        w.writeheader()
        count = {}
        for r, rec in zip(rows, pool.map(lambda r: run_one(make_job(r, o)), rows)):
            rec.update(problem=key(r), type=r["type"], solver=o.solver or "default", extension=o.extension or "", reference=r["reference"],
                       compared=grade(rec, r))
            w.writerow(rec)
            f.flush()
            c = rec["status"] + (" " + rec["compared"] if rec["compared"] else "")
            count[c] = count.get(c, 0) + 1
            print("%-40s %-8s %-7s %-18s %8.2f s  %s" % (rec["problem"], rec["status"], rec["compared"], rec.get("objective", ""),
                                                       rec.get("wall_time", 0), rec.get("message", "")), flush=True)
    print(", ".join("%s: %d" % k for k in sorted(count.items())), "->", o.out)


if __name__ == "__main__":
    main()
