"""qpinfeasible

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         QP, maximize
Solver size:  3 variables (0 integer), 1 equation, 1 slack
Model:        2 variables, 1 constraint (0 equalities), 7 linear or quadratic nonzeros
Features:     infeasible; convex; inequality constraints only
Reference:    infeasible (HiGHS on the source file)
Checked:      model equals the source; infeasible, as the source
Source:       qpinfeasible.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    m.Equation(x[0] + x[1] >= 42)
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
