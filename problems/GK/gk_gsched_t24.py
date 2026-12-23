"""gk_gsched_t24

Set:          GK, Gekko models written for solver development
Application:  24-period linear production schedule with on/off decisions
Type:         MILP, minimize
Solver size:  144 variables (48 integer), 72 equations, 48 slacks
Model:        96 variables, 72 constraints (24 equalities), 0 linear or quadratic nonzeros
Features:     mixed binary
Reference:    208.0, optimal (model author (HiGHS or exact value))
Checked:      model equals the source; same answer
Source:       gk_gsched_t24.apm
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x0 = [0, 4, 0, 0, 0, 4, 0, 0, 0, 4, 0, 0, 0, 4, 0, 0, 0, 4, 0, 0, 0, 4, 0, 0, 0, 4, 0, 0, 0, 4, 0, 0, 0, 4, 
        0, 0, 0, 4, 0, 0, 0, 4, 0, 0, 0, 4, 0, 0, 0, 4, 0, 0, 0, 4, 0, 0, 0, 4, 0, 0, 0, 4, 0, 0, 0, 4, 0, 0, 
        0, 4, 0, 0, 0, 4, 0, 0, 0, 4, 0, 0, 0, 4, 0, 0, 0, 4, 0, 0, 0, 4, 0, 0, 0, 4, 0, 0]
    lb = [0]*96
    ub = [20, 30, 1, 1, 20, 30, 1, 1, 20, 30, 1, 1, 20, 30, 1, 1, 20, 30, 1, 1, 20, 30, 1, 1, 20, 30, 1, 1, 20, 
        30, 1, 1, 20, 30, 1, 1, 20, 30, 1, 1, 20, 30, 1, 1, 20, 30, 1, 1, 20, 30, 1, 1, 20, 30, 1, 1, 20, 30, 
        1, 1, 20, 30, 1, 1, 20, 30, 1, 1, 20, 30, 1, 1, 20, 30, 1, 1, 20, 30, 1, 1, 20, 30, 1, 1, 20, 30, 1, 
        1, 20, 30, 1, 1, 20, 30, 1, 1]
    ints = {2, 3, 6, 7, 10, 11, 14, 15, 18, 19, 22, 23, 26, 27, 30, 31, 34, 35, 38, 39, 42, 43, 46, 47, 50, 51, 54, 
        55, 58, 59, 62, 63, 66, 67, 70, 71, 74, 75, 78, 79, 82, 83, 86, 87, 90, 91, 94, 95}
    x = [m.Var(x0[i], lb=lb[i], ub=ub[i], integer=integer and i in ints) for i in range(96)]
    m.Equation(x[2] + x[3] >= 0)
    m.Equation(x[1] - x[0] == -5)
    m.Equation(x[0] - 20*x[2] <= 0)
    m.Equation(x[6] - x[2] + x[7] >= 0)
    m.Equation(x[5] - x[4] - x[1] == -6)
    m.Equation(x[4] - 20*x[6] <= 0)
    m.Equation(x[10] - x[6] + x[11] >= 0)
    m.Equation(x[9] - x[8] - x[5] == -14)
    m.Equation(x[8] - 20*x[10] <= 0)
    m.Equation(x[14] - x[10] + x[15] >= 0)
    m.Equation(x[13] - x[12] - x[9] == -10)
    m.Equation(x[12] - 20*x[14] <= 0)
    m.Equation(x[18] - x[14] + x[19] >= 0)
    m.Equation(x[17] - x[16] - x[13] == -14)
    m.Equation(x[16] - 20*x[18] <= 0)
    m.Equation(x[22] - x[18] + x[23] >= 0)
    m.Equation(x[21] - x[20] - x[17] == -5)
    m.Equation(x[20] - 20*x[22] <= 0)
    m.Equation(x[26] - x[22] + x[27] >= 0)
    m.Equation(x[25] - x[24] - x[21] == -7)
    m.Equation(x[24] - 20*x[26] <= 0)
    m.Equation(x[30] - x[26] + x[31] >= 0)
    m.Equation(x[29] - x[28] - x[25] == -13)
    m.Equation(x[28] - 20*x[30] <= 0)
    m.Equation(x[34] - x[30] + x[35] >= 0)
    m.Equation(x[33] - x[32] - x[29] == -14)
    m.Equation(x[32] - 20*x[34] <= 0)
    m.Equation(x[38] - x[34] + x[39] >= 0)
    m.Equation(x[37] - x[36] - x[33] == -9)
    m.Equation(x[36] - 20*x[38] <= 0)
    m.Equation(x[42] - x[38] + x[43] >= 0)
    m.Equation(x[41] - x[40] - x[37] == -12)
    m.Equation(x[40] - 20*x[42] <= 0)
    m.Equation(x[46] - x[42] + x[47] >= 0)
    m.Equation(x[45] - x[44] - x[41] == -3)
    m.Equation(x[44] - 20*x[46] <= 0)
    m.Equation(x[50] - x[46] + x[51] >= 0)
    m.Equation(x[49] - x[48] - x[45] == -10)
    m.Equation(x[48] - 20*x[50] <= 0)
    m.Equation(x[54] - x[50] + x[55] >= 0)
    m.Equation(x[53] - x[52] - x[49] == -9)
    m.Equation(x[52] - 20*x[54] <= 0)
    m.Equation(x[58] - x[54] + x[59] >= 0)
    m.Equation(x[57] - x[56] - x[53] == -13)
    m.Equation(x[56] - 20*x[58] <= 0)
    m.Equation(x[62] - x[58] + x[63] >= 0)
    m.Equation(x[61] - x[60] - x[57] == -8)
    m.Equation(x[60] - 20*x[62] <= 0)
    m.Equation(x[66] - x[62] + x[67] >= 0)
    m.Equation(x[65] - x[64] - x[61] == -5)
    m.Equation(x[64] - 20*x[66] <= 0)
    m.Equation(x[70] - x[66] + x[71] >= 0)
    m.Equation(x[69] - x[68] - x[65] == -11)
    m.Equation(x[68] - 20*x[70] <= 0)
    m.Equation(x[74] - x[70] + x[75] >= 0)
    m.Equation(x[73] - x[72] - x[69] == -6)
    m.Equation(x[72] - 20*x[74] <= 0)
    m.Equation(x[78] - x[74] + x[79] >= 0)
    m.Equation(x[77] - x[76] - x[73] == -12)
    m.Equation(x[76] - 20*x[78] <= 0)
    m.Equation(x[82] - x[78] + x[83] >= 0)
    m.Equation(x[81] - x[80] - x[77] == -7)
    m.Equation(x[80] - 20*x[82] <= 0)
    m.Equation(x[86] - x[82] + x[87] >= 0)
    m.Equation(x[85] - x[84] - x[81] == -4)
    m.Equation(x[84] - 20*x[86] <= 0)
    m.Equation(x[90] - x[86] + x[91] >= 0)
    m.Equation(x[89] - x[88] - x[85] == -4)
    m.Equation(x[88] - 20*x[90] <= 0)
    m.Equation(x[94] - x[90] + x[95] >= 0)
    m.Equation(x[93] - x[92] - x[89] == -7)
    m.Equation(x[92] - 20*x[94] <= 0)
    m.Minimize(x[0] + x[40] + x[44] + x[48] + x[52] + x[56] + x[60] + x[64] + x[68] + x[72] + x[76] + x[4] + x[80]
        + x[84] + x[88] + x[92] + x[8] + x[12] + x[16] + x[20] + x[24] + x[28] + x[32] + x[36] + 0.25*x[1]
        + 0.25*x[41] + 0.25*x[45] + 0.25*x[49] + 0.25*x[53] + 0.25*x[57] + 0.25*x[61] + 0.25*x[65]
        + 0.25*x[69] + 0.25*x[73] + 0.25*x[77] + 0.25*x[5] + 0.25*x[81] + 0.25*x[85] + 0.25*x[89]
        + 0.25*x[93] + 0.25*x[9] + 0.25*x[13] + 0.25*x[17] + 0.25*x[21] + 0.25*x[25] + 0.25*x[29]
        + 0.25*x[33] + 0.25*x[37] + 6*x[3] + 6*x[43] + 6*x[47] + 6*x[51] + 6*x[55] + 6*x[59] + 6*x[63]
        + 6*x[67] + 6*x[71] + 6*x[75] + 6*x[79] + 6*x[7] + 6*x[83] + 6*x[87] + 6*x[91] + 6*x[95] + 6*x[11]
        + 6*x[15] + 6*x[19] + 6*x[23] + 6*x[27] + 6*x[31] + 6*x[35] + 6*x[39])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
