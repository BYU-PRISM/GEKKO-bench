"""sub-mps

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  14 variables (3 integer), 5 equations, 5 slacks
Model:        9 variables, 5 constraints (0 equalities), 21 linear or quadratic nonzeros
Features:     mixed binary; inequality constraints only
Reference:    380.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       sub.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x += [m.Var(0, lb=0) for _ in range(6)]
    m.Equation(x[3] + x[5] + x[7] >= 80)
    m.Equation(x[4] + x[6] + x[8] >= 70)
    m.Equation(x[3] - 100*x[0] + x[4] <= 0)
    m.Equation(x[5] - 150*x[1] + x[6] <= 0)
    m.Equation(x[7] - 90*x[2] + x[8] <= 0)
    m.Minimize(4*x[3] + 5*x[4] + 3*x[5] + 6*x[6] + 5*x[7] + 2*x[8])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
