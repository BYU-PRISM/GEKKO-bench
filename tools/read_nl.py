"""Reader for AMPL .nl files (text 'g' and binary 'b'), written from the published format description."""
import struct
from model import Model, Part, Unsupported, INF

UN = {15: "abs", 37: "tanh", 38: "tan", 39: "sqrt", 40: "sinh", 41: "sin", 42: "log10", 43: "log", 44: "exp",
      45: "cosh", 46: "cos", 47: "atanh", 49: "atan", 50: "asinh", 51: "asin", 52: "acosh", 53: "acos"}
BIN = {0: "+", 1: "-", 2: "*", 3: "/", 5: "^", 76: "^", 78: "^"}
BAD = {4: "mod", 6: "less", 11: "min", 12: "max", 13: "floor", 14: "ceil", 34: "not", 35: "if", 48: "atan2",
       55: "integer division", 56: "precision", 57: "round", 58: "trunc", 64: "piecewise-linear term", 65: "if"}


class Text:
    def __init__(self, data):
        self.L, self.i = data.decode("latin-1").split("\n"), 10

    def line(self):
        s = self.L[self.i].split("#")[0].split()
        self.i += 1
        return s

    def key(self):
        while self.i < len(self.L):
            s = self.L[self.i].split("#")[0].strip()
            if s:
                self.i += 1
                self.h = s[1:].split()
                return s[0]
            self.i += 1
        return None

    def ints(self, k):
        return [int(v) for v in self.h[:k]]

    def pair(self):
        a = self.line()
        return int(a[0]), float(a[1])

    def int1(self):
        return int(self.line()[0])

    def bound(self):
        a = self.line()
        if a[0] == "5":
            raise Unsupported("complementarity constraint")
        return int(a[0]), [float(v) for v in a[1:]]

    def node(self):
        s = self.L[self.i].split("#")[0].strip()
        self.i += 1
        c = s[0]
        if c in "nsl":
            return "n", float(s[1:])
        return c, (int(s[1:].split()[0]) if c in "vo" else None)

    def name(self):
        return self.h[2] if len(self.h) > 2 else ""


class Binary:
    def __init__(self, data):
        p = 0
        for _ in range(10):
            p = data.index(b"\n", p) + 1
        self.d, self.p = data, p

    def rd(self, f):
        v = struct.unpack_from("<" + f, self.d, self.p)
        self.p += struct.calcsize("<" + f)
        return v

    def key(self):
        if self.p >= len(self.d):
            return None
        c = chr(self.d[self.p])
        self.p += 1
        return c

    def ints(self, k):
        return list(self.rd("%di" % k))

    def pair(self):
        return self.rd("id")

    def int1(self):
        return self.rd("i")[0]

    def bound(self):
        k = int(chr(self.d[self.p]))
        self.p += 1
        if k == 5:
            raise Unsupported("complementarity constraint")
        return k, list(self.rd({0: "2d", 1: "d", 2: "d", 3: "", 4: "d"}[k]))

    def node(self):
        c = chr(self.d[self.p])
        self.p += 1
        if c == "n":
            return "n", self.rd("d")[0]
        if c == "s":
            return "n", float(self.rd("h")[0])
        if c == "l":
            return "n", float(self.rd("i")[0])
        return c, (self.rd("i")[0] if c in "vo" else None)

    def name(self):
        k = self.rd("i")[0]
        s = self.d[self.p:self.p + k].decode()
        self.p += k
        return s


def expr(r):
    c, v = r.node()
    if c == "n":
        return ("n", v)
    if c == "v":
        return ("v", v)
    if c != "o":
        raise Unsupported("imported function" if c == "f" else "expression node '%s'" % c)
    if v in BIN:
        a = expr(r)
        return (BIN[v], a, expr(r))
    if v == 16:
        return ("neg", expr(r))
    if v == 77:
        return ("^", expr(r), ("n", 2.0))
    if v in UN:
        return ("f", UN[v], expr(r))
    if v == 54:
        k = r.int1()
        return ("sum", [expr(r) for _ in range(k)])
    raise Unsupported("operator '%s' inside an expression" % BAD.get(v, "o%d" % v))


def read_nl(path, name):
    data = open(path, "rb").read()
    head, p = [], 0
    for _ in range(10):
        q = data.index(b"\n", p)
        head.append(data[p:q].decode("latin-1").split("#")[0].split())
        p = q + 1
    H = [[int(float(v)) for v in h] if k else h for k, h in enumerate(head)]
    n, nc, no = H[1][:3]
    if len(H[1]) > 5 and H[1][5]:
        raise Unsupported("logical constraints")
    if len(H[2]) > 2 and any(H[2][2:4]):
        raise Unsupported("complementarity constraint")
    nlvc, nlvo, nlvb = H[4][:3]
    nbv, niv, nlvbi, nlvci, nlvoi = H[6][:5]
    r = Text(data) if data[:1] == b"g" else Binary(data)
    m = Model(name, n)

    def ints(a, b):
        for j in range(a, b):
            m.isint[j] = True
    # AMPL variable order: nonlinear in both | in constraints only | in objectives only | linear | binary | integer
    ints(nlvb - nlvbi, nlvb)
    ints(nlvc - nlvci, nlvc)
    ints(max(nlvo, nlvc) - nlvoi, max(nlvo, nlvc))
    ints(n - nbv - niv, n)
    con, lin, rng = [None] * nc, [dict() for _ in range(nc)], [(-INF, INF)] * nc
    objs, glin, defs = {}, {}, {}

    def bnd():
        k, v = r.bound()
        return {0: lambda: (v[0], v[1]), 1: lambda: (-INF, v[0]), 2: lambda: (v[0], INF),
                3: lambda: (-INF, INF), 4: lambda: (v[0], v[0])}[k]()
    while True:
        k = r.key()
        if k is None:
            break
        if k == "C":
            i, = r.ints(1)
            con[i] = expr(r)
        elif k == "O":
            i, s = r.ints(2)
            objs[i] = (s, expr(r))
        elif k == "V":
            i, nl, _ = r.ints(3)
            d = dict(r.pair() for _ in range(nl))
            defs[i] = Part(expr(r), d)
        elif k == "J" or k == "G":
            i, c = r.ints(2)
            d = dict(r.pair() for _ in range(c))
            if k == "J":
                lin[i] = d
            else:
                glin[i] = d
        elif k == "r":
            rng = [bnd() for _ in range(nc)]
        elif k == "b":
            for j in range(n):
                m.lb[j], m.ub[j] = bnd()
        elif k == "x" or k == "d":
            c, = r.ints(1)
            for _ in range(c):
                j, v = r.pair()
                if k == "x":
                    m.x0[j] = v
        elif k == "k" or k == "K":
            c, = r.ints(1)
            for _ in range(c):
                r.int1()
        elif k == "S":
            t, c = r.ints(2)
            nm = r.name()
            if nm in ("sosno", "ref", "sos", "sosref"):
                raise Unsupported("SOS set")
            for _ in range(c):
                r.pair() if (t & 4 or isinstance(r, Text)) else r.rd("ii")
        elif k == "F":
            raise Unsupported("imported function")
        elif k == "L":
            raise Unsupported("logical constraints")
        else:
            raise ValueError("unknown .nl segment %r" % k)

    # defined variables must be numbered in dependency order
    order = {}
    for i in defs:
        order[i] = n + len(order)

    def ren(e):
        t = e[0]
        if t == "v":
            return e if e[1] < n else ("v", order[e[1]])
        if t == "n":
            return e
        if t == "sum":
            return ("sum", [ren(a) for a in e[1]])
        if t == "neg":
            return ("neg", ren(e[1]))
        if t == "f":
            return ("f", e[1], ren(e[2]))
        return (t, ren(e[1]), ren(e[2]))

    def part(e, d):
        d = {(j if j < n else order[j]): c for j, c in d.items() if c != 0}
        if e is None or e[0] == "n":
            return Part(None, d, None, e[1] if e else 0.0)
        return Part(ren(e), d)
    m.defs = [part(p.expr, p.lin) for p in defs.values()]
    m.rows = [(part(con[i], lin[i]),) + tuple(rng[i]) for i in range(nc)]
    if objs or glin:
        i = min(list(objs) + list(glin))
        s, e = objs.get(i, (0, None))
        m.obj = part(e, glin.get(i, {}))
        m.sense = "max" if s else "min"
        if no > 1:
            m.notes.append("source has %d objectives; the first is used" % no)
    return m
