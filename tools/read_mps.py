"""MPS / QPS reader (fixed and free form, RANGES, integer markers, QUADOBJ, QMATRIX, QCMATRIX) and QPLIB reader."""
import bz2
import gzip
from model import Model, Part, Unsupported, INF


def _text(path):
    raw = open(path, "rb").read()
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    elif raw[:3] == b"BZh":
        raw = bz2.decompress(raw)
    return raw.decode("latin-1").splitlines()


def flt(s):
    try:
        return float(s)
    except ValueError:
        return float(s.upper().replace("D", "E"))       # Fortran double-precision exponent


def _fixed(s):
    s = s.expandtabs().ljust(61)
    f = [s[1:3], s[4:12], s[14:22], s[24:36], s[39:47], s[49:61]]
    return [v.strip() for v in f]


def read_mps(path, name):
    lines = _text(path)
    try:
        return _read(lines, name, False)
    except Unsupported:
        raise
    except Exception as free_error:
        try:
            m = _read(lines, name, True)       # names with blanks: column positions decide
        except Unsupported:
            raise
        except Exception:
            raise free_error
        m.notes.append("fixed-column MPS")
        return m


def _read(lines, name, fixed):
    sec, rows, kind, rix, free, objname = None, [], [], {}, set(), None
    cix, cols, isint, mark, sense, objs = {}, [], [], False, "min", None
    rhs, rng, bnds, quad, qrow = {}, {}, [], {}, None
    objconst = 0.0

    def vals(f, lead):
        """pairs (name, value) of a data line; the set name in RHS / RANGES may be missing"""
        if not fixed:
            f = f[lead:] if len(f) % 2 == lead % 2 else f
            if len(f) % 2:
                raise ValueError("odd field count")
            return [(f[i], flt(f[i + 1])) for i in range(0, len(f), 2)]
        return [(f[i], flt(f[i + 1])) for i in (2, 4) if f[i + 1]]
    for s in lines:
        if not s.strip() or s[0] == "*":
            continue
        if s[0] not in " \t":
            f = s.split()
            sec = f[0].upper()
            if sec == "ENDATA":
                break
            if sec == "OBJSENSE" and len(f) > 1:
                sense = "max" if f[1].upper().startswith("MAX") else "min"
            if sec == "QCMATRIX":
                qrow = f[1]
                quad.setdefault(qrow, [])
            if sec in ("SOS", "SOS1", "SOS2", "SETS", "INDICATORS", "CSECTION", "PWLOBJ", "GENCONS", "LAZYCONS", "USERCUTS",
                       "QSECTION", "BRANCH"):
                if sec in ("LAZYCONS", "USERCUTS", "BRANCH"):
                    raise Unsupported(sec + " section")
                raise Unsupported({"SOS": "SOS set", "SOS1": "SOS set", "SOS2": "SOS set", "SETS": "SOS set",
                                   "INDICATORS": "indicator constraint"}.get(sec, sec + " section"))
            if sec not in ("NAME", "ROWS", "COLUMNS", "RHS", "RANGES", "BOUNDS", "OBJSENSE", "OBJSENSEMAX", "QUADOBJ",
                           "QMATRIX", "QCMATRIX", "OBJNAME", "OBJECT"):
                raise ValueError("unknown section " + sec)
            continue
        f = _fixed(s) if fixed else s.split()
        if sec == "ROWS":
            t, r = (f[0].upper(), f[1])
            if not fixed and len(f) != 2:
                raise ValueError("row name with blanks")
            if t == "N":
                if objname is None:
                    objname = r
                    continue
                free.add(r)
                continue
            rix[r] = len(rows)
            rows.append(r)
            kind.append(t)
        elif sec == "COLUMNS":
            if "'MARKER'" in s:
                mark = "'INTORG'" in s
                continue
            c = f[1] if fixed else f[0]
            if not fixed and len(f) not in (3, 5):
                raise ValueError("column line with %d fields" % len(f))
            if c not in cix:
                cix[c] = len(cols)
                cols.append({})
                isint.append(mark)
            d = cols[cix[c]]
            for r, v in (vals(f, 1) if fixed else [(f[i], flt(f[i + 1])) for i in range(1, len(f), 2)]):
                if r not in rix and r != objname and r not in free:
                    raise ValueError("unknown row " + r)
                d[r] = d.get(r, 0.0) + v
        elif sec == "RHS":
            for r, v in vals(f, 1):
                if r == objname:
                    objconst = -v
                elif r in rix:
                    rhs[rix[r]] = v
                elif r not in free:
                    raise ValueError("unknown row " + r)
        elif sec == "RANGES":
            for r, v in vals(f, 1):
                if r in rix:
                    rng[rix[r]] = v
                elif r not in free and r != objname:
                    raise ValueError("unknown row " + r)
        elif sec == "BOUNDS":
            if fixed:
                t, c, v = f[0].upper(), f[2], f[3]
            else:
                t = f[0].upper()
                novalue = t in ("FR", "MI", "PL", "BV")
                if novalue:
                    c, v = (f[2] if len(f) >= 3 and f[2] in cix else f[1]), ""
                else:
                    c, v = (f[2], f[3]) if len(f) >= 4 else (f[1], f[2])
            if c not in cix:
                raise ValueError("unknown column " + c)
            bnds.append((t, cix[c], flt(v) if v else None))
        elif sec in ("QUADOBJ", "QMATRIX", "QCMATRIX"):
            if fixed:
                a, prs = f[1], [(f[i], flt(f[i + 1])) for i in (2, 4) if f[i + 1]]
            else:
                a, prs = f[0], [(f[i], flt(f[i + 1])) for i in range(1, len(f), 2)]
            key = qrow if sec == "QCMATRIX" else None
            for b, v in prs:
                quad.setdefault(key, []).append((cix[a], cix[b], v, sec))
        elif sec == "OBJSENSE":
            sense = "max" if f[0 if not fixed else 1].upper().startswith("MAX") or "MAX" in s.upper() else "min"
        elif sec == "OBJNAME":
            raise Unsupported("OBJNAME section")
    n = len(cols)
    m = Model(name, n)
    m.isint, m.sense = isint, sense
    m.lb = [0.0] * n
    touched = set()
    for t, j, v in bnds:
        if t in ("UP", "UI"):
            m.ub[j] = v
            if v < 0 and j not in touched and m.lb[j] == 0:
                m.lb[j] = -INF
                m.notes.append("negative upper bound without lower bound: lower bound taken as -infinity")
            if t == "UI":
                m.isint[j] = True
        elif t in ("LO", "LI"):
            m.lb[j] = v
            if t == "LI":
                m.isint[j] = True
        elif t == "FX":
            m.lb[j] = m.ub[j] = v
        elif t == "FR":
            m.lb[j], m.ub[j] = -INF, INF
        elif t == "MI":
            m.lb[j] = -INF
        elif t == "PL":
            m.ub[j] = INF
        elif t == "BV":
            m.lb[j], m.ub[j], m.isint[j] = 0.0, 1.0, True
        elif t in ("SC", "SI", "SN"):
            raise Unsupported("semicontinuous variable")
        else:
            raise ValueError("bound type " + t)
        if t in ("LO", "LI", "FX", "FR", "MI", "BV"):
            touched.add(j)
    bounded = {j for _, j, _ in bnds}
    dflt = [j for j in range(n) if isint[j] and j not in bounded]
    if dflt:
        for j in dflt:
            m.ub[j] = 1.0
        m.notes.append("%d integer columns without bounds: taken as binary (MPS default)" % len(dflt))
    m.lb = [-INF if v <= -1e20 else v for v in m.lb]
    m.ub = [INF if v >= 1e20 else v for v in m.ub]
    parts = [Part() for _ in rows]
    obj = Part(const=objconst)
    for j, d in enumerate(cols):
        for r, v in d.items():
            if v == 0:
                continue
            if r == objname:
                obj.lin[j] = v
            elif r in rix:
                parts[rix[r]].lin[j] = v
    for key, q in quad.items():
        tgt = obj if key is None else parts[rix[key]]
        acc = {}
        for i, j, v, sc in q:
            a, b = min(i, j), max(i, j)
            # objective is 1/2 x'Qx; QUADOBJ lists one triangle, QMATRIX both; QCMATRIX is x'Qx with both triangles
            w = v if sc == "QCMATRIX" else (0.5 * v if (i == j or sc == "QMATRIX") else v)
            acc[a, b] = acc.get((a, b), 0.0) + w
        tgt.quad = [(a, b, w) for (a, b), w in acc.items() if w != 0]
    for i, p in enumerate(parts):
        b, t = rhs.get(i, 0.0), kind[i]
        lo, hi = {"L": (-INF, b), "G": (b, INF), "E": (b, b)}[t]
        if i in rng:
            R = rng[i]
            if t == "L":
                lo = b - abs(R)
            elif t == "G":
                hi = b + abs(R)
            else:
                lo, hi = (b, b + R) if R >= 0 else (b + R, b)
        m.rows.append((p, -INF if lo <= -1e20 else lo, INF if hi >= 1e20 else hi))
    m.obj = obj
    # MPS has no start point: use 0 moved into the bounds
    m.x0 = [min(max(0.0, m.lb[j]), m.ub[j]) for j in range(n)]
    return m


def read_qplib(path, name):
    it = (s.split("#")[0].split() for s in _text(path))
    it = (s for s in it if s)

    def one():
        return next(it)[0]

    def defaults(n):
        d = float(one())
        v = [d] * n
        for _ in range(int(one())):
            a = next(it)
            v[int(a[0]) - 1] = float(a[1])
        return v
    one()
    code = one()
    sense = "max" if one().lower().startswith("max") else "min"
    n = int(one())
    nc = 0 if code[2] in "NB" else int(one())
    m = Model(name, n)
    m.sense = sense
    obj = Part()
    if code[0] != "L":
        for _ in range(int(one())):
            i, j, v = next(it)
            obj.quad.append((int(j) - 1, int(i) - 1, 0.5 * float(v)))
    b0 = defaults(n)
    obj.lin = {j: v for j, v in enumerate(b0) if v != 0}
    obj.const = float(one())
    parts = [Part() for _ in range(nc)]
    if nc:
        if code[2] not in "L":
            for _ in range(int(one())):
                k, i, j, v = next(it)
                parts[int(k) - 1].quad.append((int(j) - 1, int(i) - 1, 0.5 * float(v)))
        for _ in range(int(one())):
            k, j, v = next(it)
            parts[int(k) - 1].lin[int(j) - 1] = float(v)
    inf = float(one())
    if nc:
        lo, hi = defaults(nc), defaults(nc)
    if code[1] == "B":
        m.lb, m.ub, m.isint = [0.0] * n, [1.0] * n, [True] * n
    else:
        m.lb, m.ub = defaults(n), defaults(n)
        if code[1] == "I":
            m.isint = [True] * n
        elif code[1] in "MG":
            m.isint = [t != 0 for t in defaults(n)]
    m.x0 = defaults(n)
    m.lb = [-INF if v <= -inf else v for v in m.lb]
    m.ub = [INF if v >= inf else v for v in m.ub]
    m.obj = obj
    if nc:
        m.rows = [(p, -INF if a <= -inf else a, INF if b >= inf else b) for p, a, b in zip(parts, lo, hi)]
    m.x0 = [min(max(v, m.lb[j]), m.ub[j]) for j, v in enumerate(m.x0)]
    return m


def from_highs(path, name):
    """LP-format files through highspy (optional package)."""
    import highspy
    h = highspy.Highs()
    h.setOptionValue("output_flag", False)
    if h.readModel(str(path)) == highspy.HighsStatus.kError:
        raise ValueError("HiGHS cannot read the file")
    lp = h.getLp()
    q = h.getModel().hessian_
    m = Model(name, lp.num_col_)
    clip = lambda v: INF if v >= 1e20 else -INF if v <= -1e20 else v
    m.lb, m.ub = [clip(v) for v in lp.col_lower_], [clip(v) for v in lp.col_upper_]
    if len(lp.integrality_):
        kinds = [int(t) for t in lp.integrality_]
        if max(kinds) > 1:
            raise Unsupported("semicontinuous variable")
        m.isint = [t == 1 for t in kinds]
    m.sense = "max" if lp.sense_ == highspy.ObjSense.kMaximize else "min"
    m.obj = Part(lin={j: v for j, v in enumerate(lp.col_cost_) if v}, const=lp.offset_)
    if q.dim_:
        for j in range(q.dim_):
            for k in range(q.start_[j], q.start_[j + 1]):
                i = q.index_[k]
                m.obj.quad.append((j, i, q.value_[k] * (0.5 if i == j else 1.0)))
    parts = [Part() for _ in range(lp.num_row_)]
    a = lp.a_matrix_
    st, ix, va = list(a.start_), list(a.index_), list(a.value_)
    colwise = a.format_ == highspy.MatrixFormat.kColwise
    for k in range(len(st) - 1):
        for p in range(st[k], st[k + 1]):
            r, c = (ix[p], k) if colwise else (k, ix[p])
            parts[r].lin[c] = va[p]
    m.rows = [(p, clip(lo), clip(hi)) for p, lo, hi in zip(parts, lp.row_lower_, lp.row_upper_)]
    m.x0 = [min(max(0.0, l), u) for l, u in zip(m.lb, m.ub)]
    return m
