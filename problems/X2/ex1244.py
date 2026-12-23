"""ex1244

Set:          X2, MINLPLib
Application:  Simultaneous Optimization for HEN Synthesis
Type:         MINLP, minimize
Solver size:  194 variables (23 integer), 129 equations, 99 slacks
Model:        95 variables, 129 constraints (30 equalities), 416 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; functions: division
Reference:    82042.90522, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex1244.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(23)]
    x += [m.Var(1, lb=1) for _ in range(29)]
    x += [m.Var(77, lb=77, ub=159) for _ in range(4)]
    x += [m.Var(80, lb=80, ub=267) for _ in range(4)]
    x += [m.Var(90, lb=90, ub=343) for _ in range(4)]
    x += [m.Var(26, lb=26, ub=127) for _ in range(4)]
    x += [m.Var(118, lb=118, ub=265) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(23)]
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[18] == 187.37)
    m.Equation(x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[19] == 38.148)
    m.Equation(x[12] + x[13] + x[14] + x[15] + x[16] + x[17] + x[20] == 136.114)
    m.Equation(x[0] + x[1] + x[2] + x[6] + x[7] + x[8] + x[12] + x[13] + x[14] + x[21] == 94.233)
    m.Equation(x[3] + x[4] + x[5] + x[9] + x[10] + x[11] + x[15] + x[16] + x[17] + x[22] == 288.267)
    m.Equation(2.285*x[52] - x[0] - x[3] - 2.285*x[53] == 0)
    m.Equation(2.285*x[53] - x[1] - x[4] - 2.285*x[54] == 0)
    m.Equation(2.285*x[54] - x[2] - x[5] - 2.285*x[55] == 0)
    m.Equation(0.204*x[56] - x[6] - x[9] - 0.204*x[57] == 0)
    m.Equation(0.204*x[57] - x[7] - x[10] - 0.204*x[58] == 0)
    m.Equation(0.204*x[58] - x[8] - x[11] - 0.204*x[59] == 0)
    m.Equation(0.538*x[60] - x[12] - x[15] - 0.538*x[61] == 0)
    m.Equation(0.538*x[61] - x[13] - x[16] - 0.538*x[62] == 0)
    m.Equation(0.538*x[62] - x[14] - x[17] - 0.538*x[63] == 0)
    m.Equation(0.933*x[64] - x[0] - x[6] - x[12] - 0.933*x[65] == 0)
    m.Equation(0.933*x[65] - x[1] - x[7] - x[13] - 0.933*x[66] == 0)
    m.Equation(0.933*x[66] - x[2] - x[8] - x[14] - 0.933*x[67] == 0)
    m.Equation(1.961*x[68] - x[3] - x[9] - x[15] - 1.961*x[69] == 0)
    m.Equation(1.961*x[69] - x[4] - x[10] - x[16] - 1.961*x[70] == 0)
    m.Equation(1.961*x[70] - x[5] - x[11] - x[17] - 1.961*x[71] == 0)
    m.Equation(x[52] == 159)
    m.Equation(x[56] == 267)
    m.Equation(x[60] == 343)
    m.Equation(x[66] == 26)
    m.Equation(x[70] == 118)
    m.Equation(x[53] - x[52] <= 0)
    m.Equation(x[54] - x[53] <= 0)
    m.Equation(x[55] - x[54] <= 0)
    m.Equation(x[57] - x[56] <= 0)
    m.Equation(x[58] - x[57] <= 0)
    m.Equation(x[59] - x[58] <= 0)
    m.Equation(x[61] - x[60] <= 0)
    m.Equation(x[62] - x[61] <= 0)
    m.Equation(x[63] - x[62] <= 0)
    m.Equation(x[65] - x[64] <= 0)
    m.Equation(x[66] - x[65] <= 0)
    m.Equation(x[67] - x[66] <= 0)
    m.Equation(x[69] - x[68] <= 0)
    m.Equation(x[70] - x[69] <= 0)
    m.Equation(x[71] - x[70] <= 0)
    m.Equation(-x[54] <= -77)
    m.Equation(-x[58] <= -80)
    m.Equation(-x[62] <= -90)
    m.Equation(x[64] <= 127)
    m.Equation(x[68] <= 265)
    m.Equation(2.285*x[54] - x[18] == 175.945)
    m.Equation(0.204*x[58] - x[19] == 16.32)
    m.Equation(0.538*x[62] - x[20] == 48.42)
    m.Equation(x[21] + 0.933*x[64] == 118.491)
    m.Equation(x[22] + 1.961*x[68] == 519.665)
    m.Equation(x[0] - 94.233*x[72] <= 0)
    m.Equation(x[1] - 94.233*x[73] <= 0)
    m.Equation(x[2] - 94.233*x[74] <= 0)
    m.Equation(x[3] - 187.37*x[75] <= 0)
    m.Equation(x[4] - 187.37*x[76] <= 0)
    m.Equation(x[5] - 187.37*x[77] <= 0)
    m.Equation(x[6] - 38.148*x[78] <= 0)
    m.Equation(x[7] - 38.148*x[79] <= 0)
    m.Equation(x[8] - 38.148*x[80] <= 0)
    m.Equation(x[9] - 38.148*x[81] <= 0)
    m.Equation(x[10] - 38.148*x[82] <= 0)
    m.Equation(x[11] - 38.148*x[83] <= 0)
    m.Equation(x[12] - 94.233*x[84] <= 0)
    m.Equation(x[13] - 94.233*x[85] <= 0)
    m.Equation(x[14] - 94.233*x[86] <= 0)
    m.Equation(x[15] - 136.114*x[87] <= 0)
    m.Equation(x[16] - 136.114*x[88] <= 0)
    m.Equation(x[17] - 136.114*x[89] <= 0)
    m.Equation(x[18] - 187.37*x[90] <= 0)
    m.Equation(x[19] - 38.148*x[91] <= 0)
    m.Equation(x[20] - 136.114*x[92] <= 0)
    m.Equation(x[21] - 94.233*x[93] <= 0)
    m.Equation(x[22] - 288.267*x[94] <= 0)
    m.Equation(x[23] - x[52] + x[64] + 133*x[72] <= 133)
    m.Equation(x[24] - x[53] + x[65] + 133*x[73] <= 133)
    m.Equation(x[25] - x[54] + x[66] + 133*x[74] <= 133)
    m.Equation(x[27] - x[52] + x[68] + 41*x[75] <= 41)
    m.Equation(x[28] - x[53] + x[69] + 41*x[76] <= 41)
    m.Equation(x[29] - x[54] + x[70] + 41*x[77] <= 41)
    m.Equation(x[31] - x[56] + x[64] + 241*x[78] <= 241)
    m.Equation(x[32] - x[57] + x[65] + 241*x[79] <= 241)
    m.Equation(x[33] - x[58] + x[66] + 241*x[80] <= 241)
    m.Equation(x[35] - x[56] + x[68] + 149*x[81] <= 149)
    m.Equation(x[36] - x[57] + x[69] + 149*x[82] <= 149)
    m.Equation(x[37] - x[58] + x[70] + 149*x[83] <= 149)
    m.Equation(x[39] - x[60] + x[64] + 317*x[84] <= 317)
    m.Equation(x[40] - x[61] + x[65] + 317*x[85] <= 317)
    m.Equation(x[41] - x[62] + x[66] + 317*x[86] <= 317)
    m.Equation(x[43] - x[60] + x[68] + 225*x[87] <= 225)
    m.Equation(x[44] - x[61] + x[69] + 225*x[88] <= 225)
    m.Equation(x[45] - x[62] + x[70] + 225*x[89] <= 225)
    m.Equation(x[24] - x[53] + x[65] + 133*x[72] <= 133)
    m.Equation(x[25] - x[54] + x[66] + 133*x[73] <= 133)
    m.Equation(x[26] - x[55] + x[67] + 133*x[74] <= 133)
    m.Equation(x[28] - x[53] + x[69] + 41*x[75] <= 41)
    m.Equation(x[29] - x[54] + x[70] + 41*x[76] <= 41)
    m.Equation(x[30] - x[55] + x[71] + 41*x[77] <= 41)
    m.Equation(x[32] - x[57] + x[65] + 241*x[78] <= 241)
    m.Equation(x[33] - x[58] + x[66] + 241*x[79] <= 241)
    m.Equation(x[34] - x[59] + x[67] + 241*x[80] <= 241)
    m.Equation(x[36] - x[57] + x[69] + 149*x[81] <= 149)
    m.Equation(x[37] - x[58] + x[70] + 149*x[82] <= 149)
    m.Equation(x[38] - x[59] + x[71] + 149*x[83] <= 149)
    m.Equation(x[40] - x[61] + x[65] + 317*x[84] <= 317)
    m.Equation(x[41] - x[62] + x[66] + 317*x[85] <= 317)
    m.Equation(x[42] - x[63] + x[67] + 317*x[86] <= 317)
    m.Equation(x[44] - x[61] + x[69] + 225*x[87] <= 225)
    m.Equation(x[45] - x[62] + x[70] + 225*x[88] <= 225)
    m.Equation(x[46] - x[63] + x[71] + 225*x[89] <= 225)
    m.Equation(x[47] - x[54] <= -60)
    m.Equation(x[48] - x[58] <= -60)
    m.Equation(x[49] - x[62] <= -60)
    m.Equation(x[50] + x[64] <= 300)
    m.Equation(x[51] + x[68] <= 300)
    m.Equation(x[72] + x[78] + x[84] <= 1)
    m.Equation(x[73] + x[79] + x[85] <= 1)
    m.Equation(x[74] + x[80] + x[86] <= 1)
    m.Equation(x[75] + x[81] + x[87] <= 1)
    m.Equation(x[76] + x[82] + x[88] <= 1)
    m.Equation(x[77] + x[83] + x[89] <= 1)
    m.Equation(x[72] + x[75] <= 1)
    m.Equation(x[73] + x[76] <= 1)
    m.Equation(x[74] + x[77] <= 1)
    m.Equation(x[78] + x[81] <= 1)
    m.Equation(x[79] + x[82] <= 1)
    m.Equation(x[80] + x[83] <= 1)
    m.Equation(x[84] + x[87] <= 1)
    m.Equation(x[85] + x[88] <= 1)
    m.Equation(x[86] + x[89] <= 1)
    m.Minimize(7400*x[72] + 7400*x[73] + 7400*x[74] + 7400*x[75] + 7400*x[76] + 7400*x[77] + 7400*x[78] + 7400*x[79]
        + 7400*x[80] + 7400*x[81] + 7400*x[82] + 7400*x[83] + 7400*x[84] + 7400*x[85] + 7400*x[86]
        + 7400*x[87] + 7400*x[88] + 7400*x[89] + 7400*x[90] + 7400*x[91] + 7400*x[92] + 7400*x[93]
        + 7400*x[94] + 17600*x[0]/(x[23] + x[24]) + 17600*x[1]/(x[24] + x[25])
        + 17600*x[2]/(x[25] + x[26]) + 1920*x[3]/(x[27] + x[28]) + 1920*x[4]/(x[28] + x[29])
        + 1920*x[5]/(x[29] + x[30]) + 20000*x[6]/(x[31] + x[32]) + 20000*x[7]/(x[32] + x[33])
        + 20000*x[8]/(x[33] + x[34]) + 4320*x[9]/(x[35] + x[36]) + 4320*x[10]/(x[36] + x[37])
        + 4320*x[11]/(x[37] + x[38]) + 16320*x[12]/(x[39] + x[40]) + 16320*x[13]/(x[40] + x[41])
        + 16320*x[14]/(x[41] + x[42]) + 640*x[15]/(x[43] + x[44]) + 640*x[16]/(x[44] + x[45])
        + 640*x[17]/(x[45] + x[46]) + 2400*x[18]/(x[47] + 57) + 4800*x[19]/(x[48] + 60)
        + 1120*x[20]/(x[49] + 70) + 19200*x[21]/(x[50] + 173) + 3520*x[22]/(x[51] + 35) + 110*x[21]
        + 110*x[22] + 10*x[18] + 10*x[19] + 10*x[20])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
