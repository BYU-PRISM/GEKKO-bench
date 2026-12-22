"""Check A: is the Gekko model the same problem as the source file?

The strings Gekko sends to the solver are read back with the small APM expression reader below (independent of the
writer) and compared with the source at random points.
"""
import math
import random
import re
from model import INF, evaluate

TOK = re.compile(r"\s*(\d+\.?\d*(?:[eE][+-]?\d+)?|\.\d+(?:[eE][+-]?\d+)?|[A-Za-z_]\w*|[()+\-*/^=<>])")
FUN = {"exp": math.exp, "log": math.log, "log10": math.log10, "sqrt": math.sqrt, "sin": math.sin, "cos": math.cos,
       "tan": math.tan, "sinh": math.sinh, "cosh": math.cosh, "tanh": math.tanh, "asin": math.asin, "acos": math.acos,
       "atan": math.atan, "asinh": math.asinh, "acosh": math.acosh, "atanh": math.atanh, "abs": abs}


def tokens(s):
    out, i = [], 0
    s = s.strip()
    while i < len(s):
        k = TOK.match(s, i)
        if not k:
            raise ValueError("cannot read %r" % s[i:i + 20])
        out.append(k.group(1))
        i = k.end()
    return out


def compile_rpn(tk):
    """operator precedence to postfix; no recursion, so nesting depth does not matter"""
    out, st, prev = [], [], None
    prec = {"=": 0, "<": 0, ">": 0, "<=": 0, ">=": 0, "+": 1, "-": 1, "*": 2, "/": 2, "neg": 3, "^": 4}
    i = 0
    while i < len(tk):
        t = tk[i]
        if t in "<>" and i + 1 < len(tk) and tk[i + 1] == "=":
            t = t + "="
            i += 1
        i += 1
        if t[0].isdigit() or t[0] == ".":
            out.append(float(t))
        elif t[0].isalpha() or t[0] == "_":
            if i < len(tk) and tk[i] == "(" and t in FUN:
                st.append("f:" + t)
            else:
                out.append(t)
        elif t == "(":
            st.append(t)
        elif t == ")":
            while st[-1] != "(":
                out.append("\0" + st.pop())
            st.pop()
            if st and st[-1].startswith("f:"):
                out.append("\0" + st.pop())
        else:
            if t in "+-" and (prev is None or prev in ("(", "=", "<", ">", "<=", ">=", "+", "-", "*", "/", "^")):
                if t == "-":
                    st.append("neg")
                prev = t
                continue
            while st and st[-1] != "(" and not st[-1].startswith("f:") and prec[st[-1]] >= prec[t] and t != "^":
                out.append("\0" + st.pop())
            st.append(t)
        prev = t
    while st:
        out.append("\0" + st.pop())
    return out


def run_rpn(p, x):
    """value, or (op, left, right) for a relation"""
    s = []
    for t in p:
        if t.__class__ is float:
            s.append(t)
        elif t[0] != "\0":
            v = x[t]
            if v is None:
                raise ValueError("undefined intermediate")
            s.append(v)
        else:
            o = t[1:]
            if o == "neg":
                s[-1] = -s[-1]
            elif o.startswith("f:"):
                s[-1] = FUN[o[2:]](s[-1])
            else:
                b = s.pop()
                a = s.pop()
                if o == "+":
                    v = a + b
                elif o == "-":
                    v = a - b
                elif o == "*":
                    v = a * b
                elif o == "/":
                    v = a / b
                elif o == "^":
                    v = a ** b
                    if isinstance(v, complex):
                        raise ValueError
                else:
                    v = (o, a, b)
                s.append(v)
    return s[0]


def scalar(v):
    while hasattr(v, "value"):
        v = v.value
    return v


def check(src, g, points=4, seed=1):
    """returns a dict; ok=True when everything agrees"""
    m, rnd = src, random.Random(seed)
    err = []
    names = [None] * m.n
    pv = {p.name: p for p in g._parameters}
    vs = list(g._variables)
    nfix = sum(1 for j in range(m.n) if m.lb[j] == m.ub[j])
    if len(pv) != nfix:
        err.append("fixed variables %d / %d" % (len(pv), nfix))
    iv, ip = iter(vs), iter(g._parameters)
    for j in range(m.n):
        if m.lb[j] == m.ub[j]:
            p = next(ip)
            names[j] = p.name
            if float(scalar(p.value)) != m.lb[j]:
                err.append("fixed value x[%d]" % j)
            continue
        v = next(iv)
        names[j] = v.name
        lo, hi = scalar(v.lower), scalar(v.upper)
        lo, hi = -INF if lo is None else lo, INF if hi is None else hi
        if lo != m.lb[j] or hi != m.ub[j]:
            err.append("bounds x[%d]" % j)
        if v.name.startswith("int_") != m.isint[j]:
            err.append("integer flag x[%d]" % j)
        if float(scalar(v.value)) != m.x0[j]:
            err.append("start value x[%d]" % j)
    ranges = {v.name: (v.lower, v.upper) for v in iv}
    longest = 0
    inter = []
    for q, e in zip(g._intermediates, g._inter_equations):
        e = str(e)
        longest = max(longest, len(e))
        inter.append((q.name, compile_rpn(tokens(e))))
    eqs = []
    for e in g._equations:
        e = str(e.value)
        longest = max(longest, len(e))
        eqs.append(compile_rpn(tokens(e)))
    obj = None
    if g._objectives:
        s = str(g._objectives[0])
        longest = max(longest, len(s))
        kind, _, ex = s.partition(" ")
        obj = (kind, compile_rpn(tokens(ex)))
        if kind != ("maximize" if m.sense == "max" else "minimize"):
            err.append("objective sense")
    if longest >= 15000:
        err.append("expression of %d characters" % longest)
    # rows of the source that must appear, in order
    want = []
    for i, (p, lo, hi) in enumerate(m.rows):
        if lo == -INF and hi == INF:
            continue
        if not p.lin and not p.quad and (p.expr is None or not has_var(p.expr)):
            v = evaluate_const(m, p)
            if lo - 1e-9 <= v <= hi + 1e-9:
                continue
        want.append((i, lo, hi))
    if len(want) != len(eqs):
        err.append("equations %d / %d" % (len(eqs), len(want)))
        return {"ok": False, "errors": err[:10], "longest": longest}
    seen = [0] * len(want)
    oseen, worst = 0, 0.0

    def close(a, b, scale, part):
        # rows without a nonlinear tree have a known rounding scale, so they get a much tighter limit
        nonlocal worst
        d = abs(a - b) / max(1.0 if part.expr is not None else 1e-9, abs(a), abs(b), scale)
        worst = max(worst, d)
        return d <= (1e-9 if part.expr is not None or any(j >= m.n for j in part.lin) else 1e-13)
    for k in range(points * 3):
        if k >= points and min(seen, default=1) and oseen:
            break
        x = []
        for j in range(m.n):
            a, b = m.lb[j], m.ub[j]
            if a == b:
                x.append(a)
                continue
            w = [1.0, 0.1, 10.0, 0.5][k % 4]
            lo = a if a > -INF else (min(m.x0[j], b) - w)
            hi = b if b < INF else (max(m.x0[j], a) + w)
            if hi - lo > 2 * w + 2:
                c = min(max(m.x0[j], lo), hi)
                lo, hi = max(lo, c - w), min(hi, c + w)
            x.append(lo + (hi - lo) * (0.05 + 0.9 * rnd.random()))
        fo, act = evaluate(m, x)
        mag = [math.fsum([abs(c * x[j]) for j, c in m.rows[i][0].lin.items() if j < m.n] +
                         [abs(c * x[a] * x[b]) for a, b, c in m.rows[i][0].quad]) for i, _, _ in want]
        env = dict(zip(names, x))
        for r in ranges:
            env[r] = 0.0
        for nm, p in inter:
            try:
                v = run_rpn(p, env)
                env[nm] = v if math.isfinite(v) else None
            except (ValueError, ZeroDivisionError, OverflowError):
                env[nm] = None
        rn = list(ranges)
        ri = 0
        for q, ((i, lo, hi), p) in enumerate(zip(want, eqs)):
            two = lo > -INF and hi < INF and lo != hi
            if two:
                nm = rn[ri]
                ri += 1
                if (ranges[nm][0], ranges[nm][1]) != (lo, hi):
                    err.append("range of row %d" % i)
            try:
                op, a, b = run_rpn(p, env)
                if not (math.isfinite(a) and math.isfinite(b)):
                    raise ValueError
            except (ValueError, ZeroDivisionError, OverflowError):
                if act[i] is not None and abs(act[i]) < 1e200 and mag[q] < 1e200:      # beyond that, rounding decides what overflows
                    err.append("row %d undefined only in Gekko" % i)
                continue
            if act[i] is None:
                continue        # rewriting may remove an undefined point (x**2/x); values elsewhere decide
            seen[q] += 1
            if two:
                good = op == "=" and close(b - a, act[i], mag[q], m.rows[i][0])
            else:
                side = lo if lo > -INF else hi
                good = op == ("=" if lo == hi else "<=" if hi < INF else ">=") and close(a - b, act[i] - side, max(mag[q], abs(side)), m.rows[i][0])
            if not good:
                err.append("row %d differs" % i)
        if obj:
            try:
                v = run_rpn(obj[1], env)
                if fo is not None:
                    oseen += 1
                    so = math.fsum([abs(c * x[j]) for j, c in m.obj.lin.items() if j < m.n] +
                                   [abs(c * x[a] * x[b]) for a, b, c in m.obj.quad] + [abs(m.obj.const)])
                    if not close(v, fo, so, m.obj):
                        err.append("objective differs")
            except (ValueError, ZeroDivisionError, OverflowError):
                if fo is not None:
                    err.append("objective undefined only in Gekko")
        else:
            oseen += 1
            if fo not in (None, 0.0) and (m.obj.lin or m.obj.quad or (m.obj.expr is not None and has_var(m.obj.expr))):
                err.append("objective missing")
        if len(err) > 10:
            break
    un = sum(1 for s in seen if not s) + (0 if oseen else 1)
    return {"ok": not err and not un, "errors": err[:10], "untested": un, "worst": worst, "longest": longest}


def has_var(e):
    from model import kids
    st = [e]
    while st:
        q = st.pop()
        if q[0] == "v":
            return True
        st.extend(kids(q))
    return False


def evaluate_const(m, p):
    from model import evpart
    return evpart(p, m.x0)
