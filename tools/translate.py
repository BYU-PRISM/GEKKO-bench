"""Translate .nl / .mps / .qps / .lp / .qplib files to Gekko scripts and check each one (check A).

  python translate.py FILE [FILE ...] --out DIR           one or more files
  python translate.py --list LIST.csv --out DIR --log LOG.jsonl --jobs 8
LIST.csv has the columns set,name,path. Limits: --max-size (variables, constraints) and --max-nnz.
"""
import argparse
import bz2
import csv
import gzip
import hashlib
import importlib.util
import json
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.setrecursionlimit(100000)
from model import Unsupported                       # noqa: E402
from read_nl import read_nl                         # noqa: E402
from read_mps import read_mps, read_qplib, from_highs   # noqa: E402
from write_gekko import script                      # noqa: E402
from check_model import check                       # noqa: E402


def read(path, name):
    p = path.lower()
    for z in (".gz", ".bz2"):
        p = p[:-len(z)] if p.endswith(z) else p
    if p.endswith(".nl"):
        return read_nl(path, name)
    if p.endswith(".qplib"):
        return read_qplib(path, name)
    if p.endswith(".lp"):
        return from_highs(path, name)
    return read_mps(path, name)


def load(path):
    """import a script file by path"""
    s = importlib.util.spec_from_file_location("problem_" + re.sub(r"\W", "_", os.path.basename(path)), path)
    k = importlib.util.module_from_spec(s)
    sys.dont_write_bytecode = True
    s.loader.exec_module(k)
    return k


def safe(name):
    return re.sub(r"[^A-Za-z0-9_\-.+]", "_", name)


def one(job):
    sys.setrecursionlimit(100000)
    st, name, path, out, maxsize, maxnnz = job
    rec = {"set": st, "name": name, "path": path}
    t0 = time.time()
    try:
        rec["sha256"] = hashlib.sha256(open(path, "rb").read()).hexdigest()
        raw = open(path, "rb").read()
        raw = gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else bz2.decompress(raw) if raw[:3] == b"BZh" else raw
        if len(raw) > 200 * maxnnz:         # no format needs 200 bytes per nonzero; skip the slow parse
            raise OverflowError("source text of %.1f MB" % (len(raw) / 1e6))
        del raw
        m = read(path, name)
        nz, ops = m.size()
        rec.update(n=m.n, m=len(m.rows), nint=sum(m.isint), nbin=sum(1 for j in range(m.n) if m.isint[j] and m.lb[j] >= 0 and m.ub[j] <= 1),
                   nnz=nz, ops=ops, neq=sum(1 for r in m.rows if r[1] == r[2]), nfix=sum(1 for a, b in zip(m.lb, m.ub) if a == b),
                   sense=m.sense, notes=m.notes)
        if m.n > maxsize or len(m.rows) > maxsize or max(nz, ops) > maxnnz:
            raise OverflowError("%d variables, %d constraints, %d nonzeros or operations" % (m.n, len(m.rows), max(nz, ops)))
        text = script(m, name)
        rec["model_sha"] = hashlib.sha256(text.split('"""', 2)[2].encode()).hexdigest()
        d = os.path.join(out, st)
        os.makedirs(d, exist_ok=True)
        f = os.path.join(d, safe(name) + ".py")
        with open(f, "w", encoding="utf-8", newline="\n") as h:
            h.write(text)
        rec["script"], rec["bytes"] = st + "/" + safe(name) + ".py", len(text)
        g = load(f).build()
        try:
            rec["check"] = check(m, g)
        finally:
            g.cleanup()
        rec["status"] = "ok" if rec["check"]["ok"] else "differs"
    except Unsupported as e:
        rec.update(status="unsupported", reason=str(e))
    except OverflowError as e:
        rec.update(status="too-large", reason=str(e))
    except Exception as e:
        import traceback
        rec.update(status="error", reason="%s: %s" % (type(e).__name__, str(e)[:200]), trace=traceback.format_exc()[-500:])
    rec["seconds"] = round(time.time() - t0, 2)
    return rec


def main():
    a = argparse.ArgumentParser()
    a.add_argument("files", nargs="*")
    a.add_argument("--list")
    a.add_argument("--set", default="local")
    a.add_argument("--out", default="problems")
    a.add_argument("--log", default="translate.jsonl")
    a.add_argument("--jobs", type=int, default=1)
    a.add_argument("--max-size", type=int, default=5000)
    a.add_argument("--max-nnz", type=int, default=20000)
    o = a.parse_args()
    jobs = [(o.set, re.sub(r"\.(nl|mps|qps|lp|qplib|gz|bz2)", "", os.path.basename(f), flags=re.I), f) for f in o.files]
    if o.list:
        jobs += [(r["set"], r["name"], r["path"]) for r in csv.DictReader(open(o.list, encoding="utf-8"))]
    jobs = [j + (o.out, o.max_size, o.max_nnz) for j in jobs]
    import multiprocessing as mp
    from collections import Counter
    c = Counter()
    with open(o.log, "a", encoding="utf-8") as log, mp.Pool(o.jobs, maxtasksperchild=40) as pool:
        for r in pool.imap_unordered(one, jobs, 1):
            c[r["set"], r["status"]] += 1
            log.write(json.dumps(r) + "\n")
            log.flush()
            if not o.list or r["status"] in ("differs", "error"):
                print(r["set"], r["name"], r["status"], r.get("reason", ""), (r.get("check") or {}).get("errors", ""), flush=True)
    for k in sorted(c):
        print(*k, c[k])


if __name__ == "__main__":
    main()
