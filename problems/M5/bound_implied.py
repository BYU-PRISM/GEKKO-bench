"""bound_implied

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  113 variables (96 integer), 56 equations, 1 slack
Model:        112 variables, 56 constraints (55 equalities), 177 linear or quadratic nonzeros
Features:     mixed binary; no objective (feasibility)
Reference:    0.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       bound_implied.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(76)]
    x += [m.Var(0, lb=0, ub=16) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=16))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=16))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x += [m.Var(0, lb=0, ub=16) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=16))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=16))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=16))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=16))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=16))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=16))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=16))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=16))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=16))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    m.Equation(x[0] - x[1] - x[2] == 0)
    m.Equation(x[3] - x[4] - x[5] == 0)
    m.Equation(x[102] - x[6] == 0)
    m.Equation(x[6] - x[7] == 0)
    m.Equation(x[70] - x[8] + x[88] == 0)
    m.Equation(x[9] - x[10] - x[11] == 0)
    m.Equation(x[87] - x[12] == 0)
    m.Equation(x[13] - x[14] - x[15] == 0)
    m.Equation(x[71] - x[16] + x[80] == 0)
    m.Equation(x[17] - x[18] - x[19] == 0)
    m.Equation(x[21] - x[22] - x[23] == 0)
    m.Equation(x[83] - x[25] == 0)
    m.Equation(x[26] - x[27] == 0)
    m.Equation(x[28] - x[29] - x[30] == 0)
    m.Equation(x[32] - x[33] - x[34] == 0)
    m.Equation(x[93] - x[35] == 0)
    m.Equation(x[36] - x[37] - x[38] == 0)
    m.Equation(x[39] - x[40] - x[41] == 0)
    m.Equation(x[99] - x[42] == 0)
    m.Equation(x[42] - x[43] - x[44] == 0)
    m.Equation(x[45] - x[46] - x[47] == 0)
    m.Equation(x[48] - x[49] - x[50] == 0)
    m.Equation(x[72] - x[51] == 0)
    m.Equation(x[51] - x[52] - x[53] == 0)
    m.Equation(x[73] - x[55] + x[108] == 0)
    m.Equation(x[55] - x[56] - x[57] == 0)
    m.Equation(x[58] - x[59] - x[60] == 0)
    m.Equation(x[104] - x[61] == 0)
    m.Equation(x[61] - x[62] - x[63] == 0)
    m.Equation(x[109] - x[64] == 0)
    m.Equation(x[64] - x[65] - x[66] == 0)
    m.Equation(x[74] - x[67] + x[111] == 0)
    m.Equation(x[75] - x[68] == 0)
    m.Equation(x[68] - x[69] == 0)
    m.Equation(x[76] - x[70] - x[71] - x[72] - x[73] - x[74] - x[75] == 0)
    m.Equation(x[31] - x[78] + x[79] == 0)
    m.Equation(x[20] - x[79] - x[80] == 0)
    m.Equation(x[14] + x[46] - x[81] == 0)
    m.Equation(x[18] - x[82] - x[83] + x[84] == 0)
    m.Equation(x[34] - x[85] + x[107] == 0)
    m.Equation(x[53] + x[69] - x[87] - x[88] == 0)
    m.Equation(x[7] - x[89] == 0)
    m.Equation(x[27] + x[29] - x[90] == 0)
    m.Equation(x[30] + x[40] - x[91] == 0)
    m.Equation(x[110] - x[92] - x[93] == 0)
    m.Equation(x[1] + x[86] - x[94] - x[95] == 0)
    m.Equation(x[66] + x[77] - x[96] - x[97] == 0)
    m.Equation(x[57] - x[98] - x[99] - x[100] + x[103] == 0)
    m.Equation(x[24] + x[82] - x[101] - x[102] == 0)
    m.Equation(x[105] - x[103] - x[104] == 0)
    m.Equation(x[54] + x[101] - x[106] == 0)
    m.Equation(x[10] - x[107] == 0)
    m.Equation(x[33] + x[85] - x[110] == 0)
    m.Equation(x[25] == 1)
    m.Equation(x[35] == 1)
    m.Equation(100*x[2] + 100*x[5] + 100*x[11] + 25*x[12] + 25*x[15] + 100*x[19] + 25*x[22] + 100*x[23] + 100*x[27]
        + 25*x[30] + 25*x[31] + 100*x[34] + 100*x[41] + 100*x[44] + 25*x[47] + 25*x[54] + 25*x[59]
        + 100*x[60] + 100*x[63] <= 650)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
