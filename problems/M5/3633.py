"""3633

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  15 variables (1 integer), 12 equations, 2 slacks
Model:        13 variables, 12 constraints (10 equalities), 29 linear or quadratic nonzeros
Features:     mixed binary; wide coefficient range (8e+06)
Reference:    0.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       3633.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x += [m.Var(0) for _ in range(9)]
    m.Equation(x[1] - x[2] + 5*x[3] == 5)
    m.Equation(-x[4] - x[5] == 1)
    m.Equation(x[6] - 5*x[3] <= 0)
    m.Equation(-x[7] - x[8] == 1)
    m.Equation(8000000*x[9] - x[10] == 0)
    m.Equation(x[9] - x[0] + x[10] == 1)
    m.Equation(6*x[2] - 5*x[11] == 0)
    m.Equation(128*x[5] + 128*x[7] == 1)
    m.Equation(5*x[3] - x[6] + x[11] <= 5)
    m.Equation(-x[0] - x[4] == 1)
    m.Equation(-x[1] - x[8] == 1)
    m.Equation(x[6] - x[1] + x[12] == 4)
    m.Minimize(x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
