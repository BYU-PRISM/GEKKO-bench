"""gk_gsched_linesched

Set:          GK, Gekko models written for solver development
Application:  Gekko linear production scheduling with on/off decisions
Type:         MILP, minimize
Solver size:  72 variables (24 integer), 36 equations, 24 slacks
Model:        48 variables, 36 constraints (12 equalities), 0 linear or quadratic nonzeros
Features:     mixed binary
Reference:    90.0, optimal (model author (HiGHS or exact value))
Checked:      model equals the source; same answer
Source:       gk_gsched_linesched.apm
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(4, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(4, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(4, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(4, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(4, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(4, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(4, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(4, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(4, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(4, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(4, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(4, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    m.Equation(x[2] + x[3] >= 0)
    m.Equation(x[1] - x[0] == -4)
    m.Equation(x[0] - 20*x[2] <= 0)
    m.Equation(x[6] - x[2] + x[7] >= 0)
    m.Equation(x[5] - x[4] - x[1] == -5)
    m.Equation(x[4] - 20*x[6] <= 0)
    m.Equation(x[10] - x[6] + x[11] >= 0)
    m.Equation(x[9] - x[8] - x[5] == -12)
    m.Equation(x[8] - 20*x[10] <= 0)
    m.Equation(x[14] - x[10] + x[15] >= 0)
    m.Equation(x[13] - x[12] - x[9] == -6)
    m.Equation(x[12] - 20*x[14] <= 0)
    m.Equation(x[18] - x[14] + x[19] >= 0)
    m.Equation(x[17] - x[16] - x[13] == -9)
    m.Equation(x[16] - 20*x[18] <= 0)
    m.Equation(x[22] - x[18] + x[23] >= 0)
    m.Equation(x[21] - x[20] - x[17] == -3)
    m.Equation(x[20] - 20*x[22] <= 0)
    m.Equation(x[26] - x[22] + x[27] >= 0)
    m.Equation(x[25] - x[24] - x[21] == -14)
    m.Equation(x[24] - 20*x[26] <= 0)
    m.Equation(x[30] - x[26] + x[31] >= 0)
    m.Equation(x[29] - x[28] - x[25] == -7)
    m.Equation(x[28] - 20*x[30] <= 0)
    m.Equation(x[34] - x[30] + x[35] >= 0)
    m.Equation(x[33] - x[32] - x[29] == -5)
    m.Equation(x[32] - 20*x[34] <= 0)
    m.Equation(x[38] - x[34] + x[39] >= 0)
    m.Equation(x[37] - x[36] - x[33] == -11)
    m.Equation(x[36] - 20*x[38] <= 0)
    m.Equation(x[42] - x[38] + x[43] >= 0)
    m.Equation(x[41] - x[40] - x[37] == -4)
    m.Equation(x[40] - 20*x[42] <= 0)
    m.Equation(x[46] - x[42] + x[47] >= 0)
    m.Equation(x[45] - x[44] - x[41] == -10)
    m.Equation(x[44] - 20*x[46] <= 0)
    m.Minimize(x[0] + x[40] + x[44] + x[4] + x[8] + x[12] + x[16] + x[20] + x[24] + x[28] + x[32] + x[36] + 0.25*x[1]
        + 0.25*x[41] + 0.25*x[45] + 0.25*x[5] + 0.25*x[9] + 0.25*x[13] + 0.25*x[17] + 0.25*x[21]
        + 0.25*x[25] + 0.25*x[29] + 0.25*x[33] + 0.25*x[37] + 6*x[3] + 6*x[43] + 6*x[47] + 6*x[7]
        + 6*x[11] + 6*x[15] + 6*x[19] + 6*x[23] + 6*x[27] + 6*x[31] + 6*x[35] + 6*x[39])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
