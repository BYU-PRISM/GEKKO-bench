"""qptestnw

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         QP, minimize
Solver size:  5 variables (0 integer), 3 equations, 3 slacks
Model:        2 variables, 3 constraints (0 equalities), 12 linear or quadratic nonzeros
Features:     convex; inequality constraints only
Reference:    -6.45, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       qptestnw.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(2)]
    m.Equation(x[0] - 2*x[1] >= -2)
    m.Equation(-x[0] - 2*x[1] >= -6)
    m.Equation(2*x[1] - x[0] >= -2)
    m.Minimize(x[0]**2 - 2*x[0] - 5*x[1] + x[1]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
