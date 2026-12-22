"""sctest

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         LP, minimize
Solver size:  11 variables (0 integer), 10 equations, 5 slacks
Model:        6 variables, 10 constraints (5 equalities), 34 linear or quadratic nonzeros
Reference:    5.75, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       sctest.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(6)]
    m.Equation(x[4] >= 3)
    m.Equation(x[4] <= 3)
    m.Equation(2*x[2] == 1)
    m.Equation(2*x[0] + 2*x[1] - 2*x[2] - 2*x[3] + 2*x[5] >= 1.5)
    m.Equation(x[5] - x[2] - x[3] <= 1)
    m.Equation(x[0] + x[5] == 1)
    m.Equation(x[0] + x[1] - x[2] + x[3] - x[5] >= 1)
    m.Equation(x[0] - x[3] + x[5] == 1)
    m.Equation(x[0] + x[1] - x[5] == 2)
    m.Equation(x[0] + x[1] - x[2] - x[3] + x[5] == 2)
    m.Minimize(x[0] + x[1] + x[2] - x[3] + x[4])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
