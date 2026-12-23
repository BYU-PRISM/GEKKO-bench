"""issue-2290

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  51 variables (2 integer), 35 equations, 21 slacks
Model:        30 variables, 35 constraints (14 equalities), 85 linear or quadratic nonzeros
Features:     mixed binary
Reference:    -1.6666666666, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       issue-2290.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(20)]
    x += [m.Var(0) for _ in range(3)]
    x += [m.Var(0, lb=0) for _ in range(2)]
    x.append(m.Var(0))
    m.Equation(x[24] == 4.5)
    m.Equation(x[29] == 21)
    m.Equation(0.08680555556*x[10] + 0.5208333333*x[20] - x[24] <= -0.45)
    m.Equation(0.08680555556*x[11] + 0.5208333333*x[21] - x[25] <= -0.45)
    m.Equation(x[24] <= 4.5)
    m.Equation(x[25] <= 4.5)
    m.Equation(x[26] <= 4.5)
    m.Equation(x[27] <= 0.1)
    m.Equation(x[6] == 0)
    m.Equation(x[8] == 0)
    m.Equation(x[4] == 0)
    m.Equation(x[0] + x[8] + x[10] + x[22] >= 1)
    m.Equation(x[12] == 0)
    m.Equation(0.08680555556*x[10] - 0.08*x[0] - 0.08333333333*x[6] + 0.08333333333*x[12] - x[24] + x[25] == 0)
    m.Equation(x[8] - x[0] + x[10] - x[14] + x[18] - x[27] == -1.1)
    m.Equation(x[0] + x[16] <= 3)
    m.Equation(x[10] + x[20] <= 3)
    m.Equation(3*x[2] + x[10] <= 3)
    m.Equation(x[0] - 3*x[2] <= 0)
    m.Equation(x[16] + x[18] <= 1000)
    m.Equation(x[14] + x[20] <= 1)
    m.Equation(x[28] <= 0.1)
    m.Equation(x[7] == 0)
    m.Equation(x[9] == 0)
    m.Equation(x[5] == 0)
    m.Equation(x[1] + x[9] + x[11] + 0.01*x[17] + 0.011*x[21] + x[23] >= 1)
    m.Equation(x[13] == 0)
    m.Equation(0.08680555556*x[11] - 0.08*x[1] - 0.08333333333*x[7] + 0.08333333333*x[13] - 0.0008*x[17]
        + 0.0009548611111*x[21] - x[25] + x[26] == 0)
    m.Equation(x[9] - x[1] + x[11] - x[15] + x[19] - x[28] == -1.1)
    m.Equation(x[1] + x[17] <= 3)
    m.Equation(x[11] + x[21] <= 3)
    m.Equation(3*x[3] + x[11] <= 3)
    m.Equation(x[1] - 3*x[3] <= 0)
    m.Equation(x[17] + x[19] <= 1000)
    m.Equation(x[15] + x[21] <= 1)
    m.Minimize(2.5*x[18] - 0.8333333333*x[14] - 0.8333333333*x[15] + 2.5*x[19])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
