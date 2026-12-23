"""issue-3433

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  126 variables (60 integer), 74 equations, 63 slacks
Model:        63 variables, 74 constraints (11 equalities), 213 linear or quadratic nonzeros
Features:     mixed binary and integer
Reference:    19.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       issue-3433.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=9, integer=integer))
    x.append(m.Var(0, lb=0, ub=2, integer=integer))
    x.append(m.Var(0, lb=0, ub=5, integer=integer))
    x += [m.Var(0, lb=0, ub=6, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=9, integer=integer))
    x.append(m.Var(0, lb=0, ub=3, integer=integer))
    x.append(m.Var(0, lb=0, ub=2, integer=integer))
    x += [m.Var(0, lb=0, ub=3, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=11, integer=integer))
    x.append(m.Var(0, lb=0, ub=2, integer=integer))
    x.append(m.Var(0, lb=0, ub=5, integer=integer))
    x += [m.Var(0, lb=0, ub=6, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=10, integer=integer))
    x.append(m.Var(0, lb=0, ub=9, integer=integer))
    x.append(m.Var(0, lb=0, ub=2, integer=integer))
    x.append(m.Var(0, lb=0, ub=5, integer=integer))
    x += [m.Var(0, lb=0, ub=6, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=9, integer=integer))
    x.append(m.Var(0, lb=0, ub=11, integer=integer))
    x.append(m.Var(0, lb=0, ub=2, integer=integer))
    x.append(m.Var(0, lb=0, ub=5, integer=integer))
    x += [m.Var(0, lb=0, ub=6, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=10, integer=integer))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(30)]
    x += [m.Var(0, lb=0) for _ in range(3)]
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] == 9)
    m.Equation(x[6] + x[7] + x[8] + x[9] + x[10] + x[11] == 3)
    m.Equation(x[12] + x[13] + x[14] + x[15] + x[16] + x[17] == 11)
    m.Equation(x[18] + x[19] + x[20] + x[21] + x[22] + x[23] == 9)
    m.Equation(x[24] + x[25] + x[26] + x[27] + x[28] + x[29] == 11)
    m.Equation(x[0] + x[6] + x[12] + x[18] + x[24] == 14)
    m.Equation(x[1] + x[7] + x[13] + x[19] + x[25] == 2)
    m.Equation(x[2] + x[8] + x[14] + x[20] + x[26] == 5)
    m.Equation(x[3] + x[9] + x[15] + x[21] + x[27] == 6)
    m.Equation(x[4] + x[10] + x[16] + x[22] + x[28] == 6)
    m.Equation(x[5] + x[11] + x[17] + x[23] + x[29] == 10)
    m.Equation(x[0] - 9*x[30] <= 0)
    m.Equation(x[1] - 2*x[31] <= 0)
    m.Equation(x[2] - 5*x[32] <= 0)
    m.Equation(x[3] - 6*x[33] <= 0)
    m.Equation(x[4] - 6*x[34] <= 0)
    m.Equation(x[5] - 9*x[35] <= 0)
    m.Equation(x[6] - 3*x[36] <= 0)
    m.Equation(x[7] - 2*x[37] <= 0)
    m.Equation(x[8] - 3*x[38] <= 0)
    m.Equation(x[9] - 3*x[39] <= 0)
    m.Equation(x[10] - 3*x[40] <= 0)
    m.Equation(x[11] - 3*x[41] <= 0)
    m.Equation(x[12] - 11*x[42] <= 0)
    m.Equation(x[13] - 2*x[43] <= 0)
    m.Equation(x[14] - 5*x[44] <= 0)
    m.Equation(x[15] - 6*x[45] <= 0)
    m.Equation(x[16] - 6*x[46] <= 0)
    m.Equation(x[17] - 10*x[47] <= 0)
    m.Equation(x[18] - 9*x[48] <= 0)
    m.Equation(x[19] - 2*x[49] <= 0)
    m.Equation(x[20] - 5*x[50] <= 0)
    m.Equation(x[21] - 6*x[51] <= 0)
    m.Equation(x[22] - 6*x[52] <= 0)
    m.Equation(x[23] - 9*x[53] <= 0)
    m.Equation(x[24] - 11*x[54] <= 0)
    m.Equation(x[25] - 2*x[55] <= 0)
    m.Equation(x[26] - 5*x[56] <= 0)
    m.Equation(x[27] - 6*x[57] <= 0)
    m.Equation(x[28] - 6*x[58] <= 0)
    m.Equation(x[29] - 10*x[59] <= 0)
    m.Equation(x[60] - 3*x[54] >= 0)
    m.Equation(x[60] - 15*x[34] >= 0)
    m.Equation(x[60] - 20*x[43] >= 0)
    m.Equation(x[60] - 4*x[30] >= 0)
    m.Equation(x[60] - 13*x[49] >= 0)
    m.Equation(x[60] - 9*x[57] >= 0)
    m.Equation(x[60] - 10*x[33] >= 0)
    m.Equation(x[60] - 10*x[42] >= 0)
    m.Equation(x[60] - 15*x[40] >= 0)
    m.Equation(x[60] - 2*x[48] >= 0)
    m.Equation(x[60] - 3*x[32] >= 0)
    m.Equation(x[60] - 11*x[59] >= 0)
    m.Equation(x[60] - 10*x[44] >= 0)
    m.Equation(x[60] - 19*x[36] >= 0)
    m.Equation(x[60] - 17*x[55] >= 0)
    m.Equation(x[0] + x[2] + x[3] + x[4] + x[6] + x[10] + x[12] + x[13] + x[14] + x[18] + x[19] + x[24] + x[25]
        + x[27] + x[29] >= 1)
    m.Equation(x[61] - 20*x[58] >= 0)
    m.Equation(x[61] - 12*x[38] >= 0)
    m.Equation(x[61] - 6*x[52] >= 0)
    m.Equation(x[61] - 7*x[41] >= 0)
    m.Equation(x[61] - 6*x[37] >= 0)
    m.Equation(x[61] - 9*x[45] >= 0)
    m.Equation(x[61] - 14*x[51] >= 0)
    m.Equation(x[61] - 18*x[50] >= 0)
    m.Equation(x[7] + x[8] + x[11] + x[15] + x[20] + x[21] + x[22] + x[28] >= 1)
    m.Equation(x[62] - 20*x[31] >= 0)
    m.Equation(x[62] - 4*x[46] >= 0)
    m.Equation(x[62] - 6*x[56] >= 0)
    m.Equation(x[62] - 7*x[35] >= 0)
    m.Equation(x[62] - 16*x[47] >= 0)
    m.Equation(x[62] - 17*x[39] >= 0)
    m.Equation(x[62] - 12*x[53] >= 0)
    m.Equation(x[1] + x[5] + x[9] + x[16] + x[17] + x[23] + x[26] >= 1)
    m.Minimize(x[60] + x[61] + x[62])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
