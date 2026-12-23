"""2821-qmatrix

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         QP, minimize
Solver size:  5 variables (0 integer), 3 equations, 0 slacks
Model:        5 variables, 3 constraints (3 equalities), 25 linear or quadratic nonzeros
Features:     convex; equality constraints only
Reference:    -6.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       2821-qmatrix.mps
Also in:      M5/2821-quadobj, M5/2821-summation
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(5)]
    m.Equation(x[0] + 3*x[1] == 4)
    m.Equation(x[2] + x[3] - 2*x[4] == 0)
    m.Equation(x[1] - x[4] == 0)
    m.Minimize(x[0]**2 - 4*x[1] - 4*x[2] - 2*x[3] - 2*x[4] - 2*x[0]*x[1] + x[3]**2 + 2*x[1]*x[2] + x[4]**2 + x[2]**2
        + 2*x[1]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
