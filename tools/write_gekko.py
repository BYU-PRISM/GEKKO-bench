"""Write a Model as a stand-alone Gekko script made of plain operators and m.Intermediate."""
from model import INF, Unsupported

LIMIT = 9000      # characters of APM text in one expression before a part is moved to an Intermediate (hard limit 15000)
TERMS = 80        # terms in one sum before it is split
SUM, MUL, NEG, POW, ATOM = 1, 2, 3, 4, 5


def num(v):
    if v == int(v) and abs(v) < 1e15:
        return str(int(v))
    return repr(float(v))


class Writer:
    def __init__(self, m):
        self.m, self.out, self.nt = m, [], 0
        self.name = {}
        self.fix = [m.lb[j] == m.ub[j] for j in range(m.n)]

    # every emitter returns (source, precedence, length of the APM text Gekko will build)
    def var(self, j):
        return (self.name[j], ATOM, 8) if j >= self.m.n else ("x[%d]" % j, ATOM, 8)

    def paren(self, a, need):
        return a[0] if a[1] >= need else "(" + a[0] + ")"

    def hoist(self, a):
        if a[1] == ATOM and a[2] <= 8:
            return a
        t = "t%d" % self.nt
        self.nt += 1
        self.out.append("%s = m.Intermediate(%s)" % (t, a[0]))
        return (t, ATOM, 8)

    def terms(self, e, sign, acc):
        """flatten sums into [(sign, node)]"""
        st = [(e, sign)]
        while st:
            q, s = st.pop()
            t = q[0]
            if t == "+":
                st += [(q[2], s), (q[1], s)]
            elif t == "-":
                st += [(q[2], -s), (q[1], s)]
            elif t == "neg":
                st.append((q[1], -s))
            elif t == "sum":
                st += [(a, s) for a in reversed(q[1])]
            else:
                acc.append((s, q))
        return acc

    def fold(self, e):
        """number of a constant subtree, else None (iterative on the operators that occur in constants)"""
        t = e[0]
        if t == "n":
            return e[1]
        if t == "v":
            return None
        if t == "sum":
            v = [self.fold(a) for a in e[1]]
            return None if None in v else sum(v)
        if t == "neg":
            a = self.fold(e[1])
            return None if a is None else -a
        if t == "f":
            a = self.fold(e[2])
            if a is None:
                return None
            from model import FN
            return FN[e[1]](a)
        a = self.fold(e[1])
        if a is None:
            return None
        b = self.fold(e[2])
        if b is None:
            return None
        return {"+": lambda: a + b, "-": lambda: a - b, "*": lambda: a * b, "/": lambda: a / b, "^": lambda: a ** b}[t]()

    def product(self, c, a):
        """c * a as (sign, emitted)"""
        s, c = (-1, -c) if c < 0 else (1, c)
        if c == 1:
            return s, a
        k = num(c)
        return s, (k + "*" + self.paren(a, POW), MUL, a[2] + len(k) + 6)

    def join(self, items, const=0.0):
        """items: [(sign, emitted)] -> one sum"""
        while True:
            total = sum(a[2] + 3 for _, a in items)
            if len(items) <= TERMS and total <= LIMIT:
                break
            new, cur, ln = [], [], 0
            for s, a in items:
                if cur and (len(cur) >= TERMS or ln + a[2] > LIMIT):
                    new.append((1, self.hoist(self.join1(cur, 0.0))))
                    cur, ln = [], 0
                cur.append((s, a))
                ln += a[2] + 3
            new.append((1, self.hoist(self.join1(cur, 0.0))) if len(cur) > 1 else cur[0])
            items = new
        return self.join1(items, const)

    def join1(self, items, const):
        if not items:
            return (num(const), ATOM if const >= 0 else NEG, 8)
        # start with a positive term when there is one, so no unary minus is needed
        k = next((i for i, (s, _) in enumerate(items) if s > 0), None)
        if k:
            items = [items[k]] + items[:k] + items[k + 1:]
        s, a = items[0]
        lead = s < 0 and const > 0          # "const - term" is a sum even though one item is left
        if s < 0:
            if const > 0:
                src, ln, const = num(const) + " - " + self.paren(a, MUL), a[2] + 12, 0.0
            else:
                src, ln = "-" + self.paren(a, POW), a[2] + 3
        else:
            src, ln = a[0], a[2]
        width = len(src)
        for s, a in items[1:]:
            p = self.paren(a, MUL)
            if width + len(p) > 100:
                src += "\n    "
                width = 4
            else:
                src += " "
            src += ("+ " if s > 0 else "- ") + p
            width += len(p) + 3
            ln += a[2] + 3
        if const:
            src += (" + " if const > 0 else " - ") + num(abs(const))
            ln += 12
        prec = SUM if (len(items) > 1 or const or lead or src[0] == "-") else items[0][1][1]
        return (src, prec, ln)

    def emit(self, e):
        v = self.fold(e)
        if v is not None:
            return (num(v), ATOM if v >= 0 else NEG, 12)
        t = e[0]
        if t == "v":
            return self.var(e[1])
        if t in ("sum", "+", "-", "neg"):
            const, items = 0.0, []
            for s, q in self.terms(e, 1, []):
                c = self.fold(q)
                if c is not None:
                    const += s * c
                else:
                    items.append(self.signed(s, q))
            return self.join(items, const)
        if t == "f":
            a = self.emit(e[2])
            if a[2] > LIMIT:
                a = self.hoist(a)
            return ("m.%s(%s)" % (e[1], a[0]), ATOM, a[2] + 8)
        if t == "*":
            s, a = self.signed(1, e)
            return a if s > 0 else ("-" + self.paren(a, POW), SUM, a[2] + 3)
        if t == "/":
            a, b = self.emit(e[1]), self.emit(e[2])
            if a[2] + b[2] > LIMIT:
                a, b = (self.hoist(a), b) if a[2] > b[2] else (a, self.hoist(b))
            ca = self.fold(e[1])
            if ca is not None and ca < 0:       # keep a leading minus outside the APM quotient
                return ("-(%s/%s)" % (num(-ca), self.paren(b, POW)), SUM, b[2] + 20)
            return (self.paren(a, MUL) + "/" + self.paren(b, POW), MUL, a[2] + b[2] + 7)
        # power
        ca = self.fold(e[1])
        b = self.emit(e[2])
        if ca is not None:
            if ca < 0:
                raise Unsupported("negative constant raised to a variable power")
            return (num(ca) + "**" + self.paren(b, ATOM), POW, b[2] + 16)
        a = self.emit(e[1])
        if a[2] + b[2] > LIMIT:
            a = self.hoist(a)
        return (self.paren(a, ATOM) + "**" + (b[0] if b[1] == ATOM else "(" + b[0] + ")"), POW, a[2] + b[2] + 7)

    def signed(self, s, q):
        """emit a non-sum node with its sign pulled out"""
        c, fs, st = 1.0, [], [q]
        while st:
            z = st.pop()
            if z[0] == "*":
                st += [z[2], z[1]]
            elif z[0] == "neg":
                c = -c
                st.append(z[1])
            else:
                f = self.fold(z)
                if f is not None:
                    c *= f
                else:
                    fs.append(z)
        ems = []
        for z in fs:
            a = self.emit(z)
            if a[2] > LIMIT // 2:
                a = self.hoist(a)
            ems.append(a)
        a = ems[0]
        for b in ems[1:]:
            if a[2] + b[2] > LIMIT:
                a = self.hoist(a)
            a = (self.paren(a, MUL) + "*" + self.paren(b, POW), MUL, a[2] + b[2] + 6)
        if c == 0:
            return s, ("0*" + self.paren(a, POW), MUL, a[2] + 8)
        s2, a = self.product(c, a)
        return s * s2, a

    def part(self, p, const=True):
        items = [self.product(c, self.var(j)) for j, c in p.lin.items()]
        for i, j, c in p.quad:
            a = ("x[%d]**2" % i, POW, 16) if i == j else ("x[%d]*x[%d]" % (i, j), MUL, 22)
            s, k = (-1, -c) if c < 0 else (1, c)
            items.append((s, a if k == 1 else (num(k) + "*" + a[0], MUL, a[2] + len(num(k)) + 6)))
        k0 = p.const
        if p.expr is not None:
            for s, q in self.terms(p.expr, 1, []):
                c = self.fold(q)
                if c is not None:
                    k0 += s * c
                else:
                    items.append(self.signed(s, q))
        return items, k0

    # ---- whole script ------------------------------------------------------------------------------------
    def variables(self):
        m, o = self.m, []
        anyint = any(m.isint)

        def spec(j):
            if self.fix[j]:
                return "m.Param(%s)" % num(m.lb[j])
            a = [num(m.x0[j])]
            if m.lb[j] > -INF:
                a.append("lb=" + num(m.lb[j]))
            if m.ub[j] < INF:
                a.append("ub=" + num(m.ub[j]))
            if m.isint[j]:
                a.append("integer=integer")
            return "m.Var(%s)" % ", ".join(a)
        if anyint:
            o.append("integer = not relax")
        sp = [spec(j) for j in range(m.n)]
        runs = []
        for s in sp:
            if runs and runs[-1][0] == s:
                runs[-1][1] += 1
            else:
                runs.append([s, 1])
        if len(runs) <= 60 or len(runs) * 45 < m.n * 12:
            o.append("x = []")
            o += ["x += [%s for _ in range(%d)]" % (s, k) if k > 1 else "x.append(%s)" % s for s, k in runs]
            return o

        def data(label, v):
            if len(set(v)) == 1:
                return "%s = [%s]*%d" % (label, v[0], len(v))
            s, w = label + " = [", 0
            for a in v:
                if w > 100:
                    s, w = s + "\n    ", 0
                s, w = s + a + ", ", w + len(a) + 2
            return s.rstrip(", ") + "]"
        none = lambda v: "None" if abs(v) == INF else num(v)
        o.append(data("x0", [num(v) for v in m.x0]))
        o.append(data("lb", [none(v) for v in m.lb]))
        o.append(data("ub", [none(v) for v in m.ub]))
        integ = ""
        if all(m.isint):
            integ = ", integer=integer"
        elif anyint:
            o.append(data("ints", [str(j) for j in range(m.n) if m.isint[j]]).replace("[", "{", 1)[:-1] + "}")
            integ = ", integer=integer and i in ints"
        new = "m.Var(x0[i], lb=lb[i], ub=ub[i]%s)" % integ
        if any(self.fix):
            o.append("x = [m.Param(lb[i]) if lb[i] is not None and lb[i] == ub[i]\n     else %s for i in range(%d)]" % (new, m.n))
        else:
            o.append("x = [%s for i in range(%d)]" % (new, m.n))
        return o

    def body(self):
        m = self.m
        self.out += self.variables()
        nd = 0
        for k, d in enumerate(m.defs):
            a = self.join(*self.part(d))
            t = "d%d" % nd
            nd += 1
            self.out.append("%s = m.Intermediate(%s)" % (t, a[0]))
            self.name[m.n + k] = t
        nr = 0
        for p, lo, hi in m.rows:
            if lo == -INF and hi == INF:
                continue
            items, k0 = self.part(p)
            if not items:
                if lo - 1e-9 <= k0 <= hi + 1e-9:
                    continue
                items = [(1, ("0*x[0]", MUL, 16))]
            if lo > -INF and hi < INF and lo != hi:
                # one bounded variable for a two-sided row
                a = self.join(items, k0)
                try:
                    start = [min(max(0.0, lo), hi), lo, hi][0]
                except Exception:
                    start = lo
                self.out.append("r%d = m.Var(%s, lb=%s, ub=%s)" % (nr, num(start), num(lo), num(hi)))
                self.out.append("m.Equation(r%d == %s)" % (nr, a[0]))
                nr += 1
                continue
            a = self.join(items, 0.0)
            op, b = ("==", lo) if lo == hi else ("<=", hi) if hi < INF else (">=", lo)
            self.out.append("m.Equation(%s %s %s)" % (a[0], op, num(b - k0)))
        if m.obj is not None:
            items, k0 = self.part(m.obj)
            if items:
                a = self.join(items, k0)
                self.out.append("m.%s(%s)" % ("Maximize" if m.sense == "max" else "Minimize", a[0]))
            elif k0:
                self.out.append("m.%s(%s)" % ("Maximize" if m.sense == "max" else "Minimize", num(k0)))     # constant objective
        return self.out


TEMPLATE = '''"""%(doc)s"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
%(body)s
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = %(solver)s            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
'''


def script(m, doc):
    body = Writer(m).body()
    text = "\n".join("    " + s.replace("\n", "\n    ") for s in body)
    return TEMPLATE % {"doc": doc, "body": text, "solver": 1 if any(m.isint) else 3}
