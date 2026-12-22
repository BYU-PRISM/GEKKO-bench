"""Type and characteristics of a Gekko model, worked out from the expressions Gekko sends to the solver."""
import re
from check_model import compile_rpn, tokens as _tokens

INFD = 99           # degree used for anything that is not a polynomial
LINEAR_OBJECTS = {"sum", "vsum", "axb", "sos1", "sos2", "state", "arx", "delay", "lag", "integral"}
NONSMOOTH = {"abs", "sign", "max", "min", "pwl", "lookup", "if"}


def tokens(s):
    return _tokens(re.sub(r"\$\s*", "ddt_", s).replace(";", ""))


def degree(rpn, deg, funcs):
    s = []
    for t in rpn:
        if t.__class__ is float:
            s.append((0, t))
        elif t[0] != "\0":
            s.append((deg.get(t[4:] if t.startswith("ddt_") else t, 0), None))
        else:
            o = t[1:]
            if o == "neg":
                s[-1] = (s[-1][0], None if s[-1][1] is None else -s[-1][1])
            elif o.startswith("f:"):
                if s[-1][0]:
                    funcs.add(o[2:])
                    s[-1] = (INFD, None)
                else:
                    s[-1] = (0, None)
            else:
                b, a = s.pop(), s.pop()
                if o in "+-=<=>=" and o != "*":
                    d = max(a[0], b[0])
                elif o == "*":
                    d = a[0] + b[0]
                elif o == "/":
                    if b[0]:
                        funcs.add("division")
                    d = a[0] if b[0] == 0 else INFD
                else:
                    k = b[1]
                    if a[0] == 0 and b[0] == 0:
                        d = 0
                    elif b[0] == 0 and k is not None and k == int(k) and k >= 0:
                        d = int(a[0] * k)
                    else:
                        funcs.add("power")
                        d = INFD
                s.append((min(d, INFD), None))
    return s[0][0] if s else 0


def num(v, d=0):
    try:
        return float(getattr(v, "value", v))
    except Exception:
        return d


def classify(m):
    deg, tags, funcs = {}, set(), set()
    nint = 0
    mode = int(m.options.IMODE)
    est, ctl = mode in (2, 5, 8), mode in (6, 9)
    obj = 0
    for p in list(m._parameters) + list(m._variables):
        kind = p.__class__.__name__
        name = p.name
        if name.startswith("int_"):
            nint += 1
        if kind == "GKParameter" or kind == "GK_Operators":
            deg[name] = 0
        elif kind in ("GK_FV", "GK_MV"):
            deg[name] = 1 if num(getattr(p, "STATUS", 0)) and mode not in (1, 4, 7) else 0
        else:
            deg[name] = 1
        if kind == "GK_CV":
            on = num(getattr(p, "FSTATUS" if est else "STATUS", 0)) if (est or ctl or mode == 3) else 0
            if on or mode == 2:
                ev = int(num(getattr(p, "EV_TYPE", 0)) or num(m.options.EV_TYPE, 1))
                obj = max(obj, 1 if ev == 1 else 2)
                tags.add("l1-objective" if ev == 1 else "least-squares")
    for q, e in zip(m._intermediates, m._inter_equations):
        try:
            deg[q.name] = degree(compile_rpn(tokens(str(e))), deg, funcs)
        except ValueError:
            deg[q.name] = INFD
    con, lin, quad, nonl, neq, ode = 0, 0, 0, 0, 0, 0
    for e in m._equations:
        s = str(getattr(e, "value", e))
        if "$" in s:
            ode += 1
        if "<" not in s and ">" not in s:
            neq += 1
        try:
            d = degree(compile_rpn(tokens(s)), deg, funcs)
        except ValueError:
            d = INFD
        con = max(con, d)
        lin, quad, nonl = lin + (d <= 1), quad + (d == 2), nonl + (d > 2)
    for o in m._objectives:
        s = str(o).split(" ", 1)[1]
        try:
            obj = max(obj, degree(compile_rpn(tokens(s)), deg, funcs))
        except ValueError:
            obj = INFD
    for o in m._objects:
        k = re.split(r"\W", str(o).split("=", 1)[-1].strip())[0].lower()
        tags.add("object:" + k)
        if k == "qobj":
            obj = max(obj, 2)
        elif k not in LINEAR_OBJECTS:
            con = INFD
            if k in NONSMOOTH:
                tags.add("nonsmooth")
    if getattr(m, "_raw", None) or getattr(m, "_compounds", None):
        con = INFD
        tags.add("raw-or-compound")
    t = ("LP", "MILP") if con <= 1 and obj <= 1 else ("QP", "MIQP") if con <= 1 and obj == 2 else ("NLP", "MINLP")
    if con == 2 and obj <= 2 and not quad == 0:
        tags.add("quadratic-constraints")
    if funcs & {"abs"}:
        tags.add("nonsmooth")
    if not m._objectives and obj == 0:
        tags.add("no-objective")
    if ode:
        tags.add("differential-equations")
    return {"type": t[1 if nint else 0], "obj_degree": obj, "con_degree": con, "linear_eq": lin, "quadratic_eq": quad,
            "nonlinear_eq": nonl, "equality_eq": neq, "gk_equations": len(m._equations), "gk_integers": nint,
            "functions": sorted(funcs), "tags": sorted(tags), "imode": mode}
