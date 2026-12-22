"""qpunbounded

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         QP, maximize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 5 linear or quadratic nonzeros
Features:     unbounded; convex; bounds only
Reference:    unbounded (HiGHS on the source file)
Checked:      model equals the source; feasible, no reference
Source:       qpunbounded.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=40))
    m.Maximize(x[0] + 0*x[0]**2 - 0.5*x[1]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
