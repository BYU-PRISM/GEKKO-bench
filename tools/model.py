"""Neutral algebraic model shared by the readers, the Gekko writer and the checker.

Expression nodes are tuples:
  ('n', value)  ('v', index)  ('sum', [nodes])  ('+'|'-'|'*'|'/'|'^', a, b)  ('neg', a)  ('f', name, a)
Index >= n refers to defs[index - n], a named common subexpression.
"""
import math

INF = float("inf")


class Unsupported(Exception):
    """The source uses a feature that ordinary Gekko syntax cannot state exactly."""


class Part:
    """nonlinear tree + linear terms + quadratic terms + constant"""
    __slots__ = ("expr", "lin", "quad", "const")

    def __init__(self, expr=None, lin=None, quad=None, const=0.0):
        self.expr, self.lin, self.quad, self.const = expr, lin or {}, quad or [], const


class Model:
    def __init__(self, name, n):
        self.name, self.n = name, n
        self.x0, self.lb, self.ub = [0.0] * n, [-INF] * n, [INF] * n
        self.isint = [False] * n
        self.defs, self.rows, self.obj, self.sense = [], [], None, "min"   # rows: (Part, lo, hi)
        self.notes = []

    def size(self):
        """(nonzeros in rows, operations + terms overall)"""
        nz = ops = 0
        for p in [r[0] for r in self.rows] + self.defs + ([self.obj] if self.obj else []):
            k = len(p.lin) + 2 * len(p.quad)
            nz += k
            ops += k + (count(p.expr) if p.expr else 0)
        return nz, ops


def kids(e):
    t = e[0]
    if t in ("n", "v"):
        return ()
    if t == "sum":
        return e[1]
    if t == "neg":
        return (e[1],)
    if t == "f":
        return (e[2],)
    return (e[1], e[2])


def count(e):
    st, c = [e], 0
    while st:
        q = st.pop()
        c += 1
        st.extend(kids(q))
    return c


FN = {"exp": math.exp, "log": math.log, "log10": math.log10, "sqrt": math.sqrt, "sin": math.sin, "cos": math.cos,
      "tan": math.tan, "sinh": math.sinh, "cosh": math.cosh, "tanh": math.tanh, "asin": math.asin,
      "acos": math.acos, "atan": math.atan, "asinh": math.asinh, "acosh": math.acosh, "atanh": math.atanh,
      "abs": abs}


def ev(e, x):
    t = e[0]
    if t == "n":
        return e[1]
    if t == "v":
        return x[e[1]]
    if t == "sum":
        return math.fsum(ev(a, x) for a in e[1])
    if t == "neg":
        return -ev(e[1], x)
    if t == "f":
        return FN[e[1]](ev(e[2], x))
    a, b = ev(e[1], x), ev(e[2], x)
    if t == "+":
        return a + b
    if t == "-":
        return a - b
    if t == "*":
        return a * b
    if t == "/":
        return a / b
    r = a ** b
    if isinstance(r, complex):
        raise ValueError("complex power")
    return r


def evpart(p, x):
    s = [p.const]
    s += [c * x[j] for j, c in p.lin.items()]
    s += [c * x[i] * x[j] for i, j, c in p.quad]
    if p.expr is not None:
        s.append(ev(p.expr, x))
    return math.fsum(s)


def evaluate(m, x):
    """objective and row activities at x; None where the source expression is undefined"""
    x = list(x[:m.n])

    def safe(p):
        try:
            v = evpart(p, x)
            return v if math.isfinite(v) else None
        except (ValueError, ZeroDivisionError, OverflowError, TypeError):
            return None
    for d in m.defs:
        x.append(safe(d))
    return (safe(m.obj) if m.obj else 0.0), [safe(r[0]) for r in m.rows]
