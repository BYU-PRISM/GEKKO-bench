"""Check B: put a point returned by Gekko into the SOURCE model; report feasibility and objective.
gekko_at() is the reverse: it puts a published solution of the source into the Gekko model.

  python tools/check_solution.py SOURCE_FILE SCRIPT --solver 3
"""
import argparse
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from model import evaluate                      # noqa: E402


def full_point(m, values):
    """values: Gekko variables in order (fixed source variables are parameters and are not in the list)"""
    it = iter(values)
    return [m.lb[j] if m.lb[j] == m.ub[j] else next(it) for j in range(m.n)]


def check_point(m, x, relax=False):
    """largest violation, absolute and relative to the size of the terms in the row, and the objective"""
    absv = relv = intv = 0.0
    y = list(x)
    for j in range(m.n):
        if m.isint[j] and not relax:
            intv = max(intv, abs(x[j] - round(x[j])))
            y[j] = float(round(x[j])) if abs(x[j] - round(x[j])) < 1e-4 else x[j]
        v = max(m.lb[j] - y[j], y[j] - m.ub[j], 0.0)
        absv, relv = max(absv, v), max(relv, v / max(1.0, abs(y[j])))
    f, act = evaluate(m, x)
    where = None
    for i, ((p, lo, hi), a) in enumerate(zip(m.rows, act)):
        if a is None:
            return {"objective": f, "abs": math.inf, "rel": math.inf, "int": intv, "row": i}
        v = max(lo - a, a - hi, 0.0)
        s = max([1.0, abs(a)] + [abs(c * x[j]) for j, c in p.lin.items() if j < m.n])
        if v / s > relv:
            where = i
        absv, relv = max(absv, v), max(relv, v / s)
    return {"objective": f, "abs": absv, "rel": relv, "int": intv, "row": where}


def gekko_at(m, g, x):
    """largest scaled violation and the objective of the Gekko model g at the source point x"""
    from check_model import compile_rpn, run_rpn, scalar, tokens
    par, var = iter(g._parameters), iter(g._variables)
    env, rel = {}, 0.0
    for j in range(m.n):
        if m.lb[j] == m.ub[j]:
            q = next(par)
            env[q.name] = float(scalar(q.value))
            rel = max(rel, abs(env[q.name] - x[j]) / max(1.0, abs(x[j])))
        else:
            q = next(var)
            lo, hi = scalar(q.lower), scalar(q.upper)
            y = float(round(x[j])) if q.name.startswith("int_") else x[j]
            rel = max(rel, abs(y - x[j]))
            env[q.name] = y
            rel = max([rel] + [d / max(1.0, abs(y)) for d in ([lo - y] if lo is not None else []) + ([y - hi] if hi is not None else [])])
    slack = {q.name: q for q in var}                    # r == f(x) with bounds on r
    env.update((n, 0.0) for n in slack)
    for q, e in zip(g._intermediates, g._inter_equations):
        env[q.name] = run_rpn(compile_rpn(tokens(str(e))), env)
    for e in g._equations:
        e = str(e.value)
        op, a, b = run_rpn(compile_rpn(tokens(e)), env)
        s = max(1.0, abs(a), abs(b))
        r = slack.get(e.split("=")[0].strip(" (")) if slack else None
        if r is not None:
            v = max(scalar(r.lower) - b, b - scalar(r.upper), 0.0)
        else:
            v = abs(a - b) if op == "=" else max(a - b, 0.0) if op[0] == "<" else max(b - a, 0.0)
        rel = max(rel, v / s)
    f = run_rpn(compile_rpn(tokens(str(g._objectives[0]).split(" ", 1)[1])), env) if g._objectives else 0.0
    return rel, f


def main():
    a = argparse.ArgumentParser()
    a.add_argument("source")
    a.add_argument("script")
    a.add_argument("--solver", type=int, default=3)
    o = a.parse_args()
    from translate import load, read
    m = read(o.source, "source")
    g = load(o.script).build()
    g.options.SOLVER = o.solver
    try:
        g.solve(disp=False)
        x = [float(v.value[0]) if hasattr(v.value, "__len__") else float(v.value) for v in g._variables]
        print(check_point(m, full_point(m, x)))
    finally:
        g.cleanup()


if __name__ == "__main__":
    main()
