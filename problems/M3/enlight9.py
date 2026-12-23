"""enlight9

Set:          M3, MIPLIB 2017 collection, easy part
Application:  Lights Out puzzle
Type:         MILP, minimize
Solver size:  162 variables (162 integer), 81 equations, 0 slacks
Model:        162 variables, 81 constraints (81 equalities), 531 linear or quadratic nonzeros
Features:     infeasible; pure binary and integer; equality constraints only
Reference:    infeasible (MIPLIB 2017 .solu file)
Checked:      model equals the source; not solved in the time limit
Source:       enlight9.mps.gz
Also in:      M4/enlight9
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(81)]
    x += [m.Var(0, lb=0, integer=integer) for _ in range(81)]
    m.Equation(x[1] + x[9] + x[10] + x[11] + x[19] - 2*x[81] == 0)
    m.Equation(x[2] + x[10] + x[11] + x[12] + x[20] - 2*x[82] == 0)
    m.Equation(x[3] + x[11] + x[12] + x[13] + x[21] - 2*x[83] == 0)
    m.Equation(x[4] + x[12] + x[13] + x[14] + x[22] - 2*x[84] == 0)
    m.Equation(x[5] + x[13] + x[14] + x[15] + x[23] - 2*x[85] == 0)
    m.Equation(x[6] + x[14] + x[15] + x[16] + x[24] - 2*x[86] == 0)
    m.Equation(x[7] + x[15] + x[16] + x[17] + x[25] - 2*x[87] == 0)
    m.Equation(x[10] + x[18] + x[19] + x[20] + x[28] - 2*x[88] == 0)
    m.Equation(x[11] + x[19] + x[20] + x[21] + x[29] - 2*x[89] == 0)
    m.Equation(x[12] + x[20] + x[21] + x[22] + x[30] - 2*x[90] == 0)
    m.Equation(x[13] + x[21] + x[22] + x[23] + x[31] - 2*x[91] == 0)
    m.Equation(x[14] + x[22] + x[23] + x[24] + x[32] - 2*x[92] == 0)
    m.Equation(x[15] + x[23] + x[24] + x[25] + x[33] - 2*x[93] == 0)
    m.Equation(x[16] + x[24] + x[25] + x[26] + x[34] - 2*x[94] == 0)
    m.Equation(x[19] + x[27] + x[28] + x[29] + x[37] - 2*x[95] == 0)
    m.Equation(x[20] + x[28] + x[29] + x[30] + x[38] - 2*x[96] == 0)
    m.Equation(x[21] + x[29] + x[30] + x[31] + x[39] - 2*x[97] == 0)
    m.Equation(x[22] + x[30] + x[31] + x[32] + x[40] - 2*x[98] == 0)
    m.Equation(x[23] + x[31] + x[32] + x[33] + x[41] - 2*x[99] == 0)
    m.Equation(x[24] + x[32] + x[33] + x[34] + x[42] - 2*x[100] == 0)
    m.Equation(x[25] + x[33] + x[34] + x[35] + x[43] - 2*x[101] == 0)
    m.Equation(x[28] + x[36] + x[37] + x[38] + x[46] - 2*x[102] == 0)
    m.Equation(x[29] + x[37] + x[38] + x[39] + x[47] - 2*x[103] == 0)
    m.Equation(x[30] + x[38] + x[39] + x[40] + x[48] - 2*x[104] == 0)
    m.Equation(x[31] + x[39] + x[40] + x[41] + x[49] - 2*x[105] == 0)
    m.Equation(x[32] + x[40] + x[41] + x[42] + x[50] - 2*x[106] == 0)
    m.Equation(x[33] + x[41] + x[42] + x[43] + x[51] - 2*x[107] == 0)
    m.Equation(x[34] + x[42] + x[43] + x[44] + x[52] - 2*x[108] == 0)
    m.Equation(x[37] + x[45] + x[46] + x[47] + x[55] - 2*x[109] == 0)
    m.Equation(x[38] + x[46] + x[47] + x[48] + x[56] - 2*x[110] == 0)
    m.Equation(x[39] + x[47] + x[48] + x[49] + x[57] - 2*x[111] == 0)
    m.Equation(x[40] + x[48] + x[49] + x[50] + x[58] - 2*x[112] == 0)
    m.Equation(x[41] + x[49] + x[50] + x[51] + x[59] - 2*x[113] == 0)
    m.Equation(x[42] + x[50] + x[51] + x[52] + x[60] - 2*x[114] == 0)
    m.Equation(x[43] + x[51] + x[52] + x[53] + x[61] - 2*x[115] == 0)
    m.Equation(x[46] + x[54] + x[55] + x[56] + x[64] - 2*x[116] == 0)
    m.Equation(x[47] + x[55] + x[56] + x[57] + x[65] - 2*x[117] == 0)
    m.Equation(x[48] + x[56] + x[57] + x[58] + x[66] - 2*x[118] == 0)
    m.Equation(x[49] + x[57] + x[58] + x[59] + x[67] - 2*x[119] == 0)
    m.Equation(x[50] + x[58] + x[59] + x[60] + x[68] - 2*x[120] == 0)
    m.Equation(x[51] + x[59] + x[60] + x[61] + x[69] - 2*x[121] == 0)
    m.Equation(x[52] + x[60] + x[61] + x[62] + x[70] - 2*x[122] == 0)
    m.Equation(x[55] + x[63] + x[64] + x[65] + x[73] - 2*x[123] == 0)
    m.Equation(x[56] + x[64] + x[65] + x[66] + x[74] - 2*x[124] == 0)
    m.Equation(x[57] + x[65] + x[66] + x[67] + x[75] - 2*x[125] == 0)
    m.Equation(x[58] + x[66] + x[67] + x[68] + x[76] - 2*x[126] == 0)
    m.Equation(x[59] + x[67] + x[68] + x[69] + x[77] - 2*x[127] == 0)
    m.Equation(x[60] + x[68] + x[69] + x[70] + x[78] - 2*x[128] == 0)
    m.Equation(x[61] + x[69] + x[70] + x[71] + x[79] - 2*x[129] == 0)
    m.Equation(x[0] + x[1] + x[2] + x[10] - 2*x[130] == 0)
    m.Equation(x[1] + x[2] + x[3] + x[11] - 2*x[131] == 0)
    m.Equation(x[2] + x[3] + x[4] + x[12] - 2*x[132] == 0)
    m.Equation(x[3] + x[4] + x[5] + x[13] - 2*x[133] == 0)
    m.Equation(x[4] + x[5] + x[6] + x[14] - 2*x[134] == 0)
    m.Equation(x[5] + x[6] + x[7] + x[15] - 2*x[135] == 0)
    m.Equation(x[6] + x[7] + x[8] + x[16] - 2*x[136] == 0)
    m.Equation(x[64] + x[72] + x[73] + x[74] - 2*x[137] == 0)
    m.Equation(x[65] + x[73] + x[74] + x[75] - 2*x[138] == 0)
    m.Equation(x[66] + x[74] + x[75] + x[76] - 2*x[139] == 0)
    m.Equation(x[67] + x[75] + x[76] + x[77] - 2*x[140] == 0)
    m.Equation(x[68] + x[76] + x[77] + x[78] - 2*x[141] == 0)
    m.Equation(x[69] + x[77] + x[78] + x[79] - 2*x[142] == 0)
    m.Equation(x[70] + x[78] + x[79] + x[80] - 2*x[143] == 0)
    m.Equation(x[0] + x[9] + x[10] + x[18] - 2*x[144] == 0)
    m.Equation(x[9] + x[18] + x[19] + x[27] - 2*x[145] == 0)
    m.Equation(x[18] + x[27] + x[28] + x[36] - 2*x[146] == 0)
    m.Equation(x[27] + x[36] + x[37] + x[45] - 2*x[147] == 0)
    m.Equation(x[36] + x[45] + x[46] + x[54] - 2*x[148] == 0)
    m.Equation(x[45] + x[54] + x[55] + x[63] - 2*x[149] == 0)
    m.Equation(x[54] + x[63] + x[64] + x[72] - 2*x[150] == 0)
    m.Equation(x[8] + x[16] + x[17] + x[26] - 2*x[151] == 0)
    m.Equation(x[17] + x[25] + x[26] + x[35] - 2*x[152] == 0)
    m.Equation(x[26] + x[34] + x[35] + x[44] - 2*x[153] == 0)
    m.Equation(x[35] + x[43] + x[44] + x[53] - 2*x[154] == 0)
    m.Equation(x[44] + x[52] + x[53] + x[62] - 2*x[155] == 0)
    m.Equation(x[53] + x[61] + x[62] + x[71] - 2*x[156] == 0)
    m.Equation(x[62] + x[70] + x[71] + x[80] - 2*x[157] == 0)
    m.Equation(x[0] + x[1] + x[9] - 2*x[158] == -1)
    m.Equation(x[63] + x[72] + x[73] - 2*x[159] == 0)
    m.Equation(x[7] + x[8] + x[17] - 2*x[160] == 0)
    m.Equation(x[71] + x[79] + x[80] - 2*x[161] == 0)
    t0 = m.Intermediate(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13]
        + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25]
        + x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32] + x[33] + x[34] + x[35] + x[36] + x[37]
        + x[38] + x[39] + x[40] + x[41] + x[42] + x[43] + x[44] + x[45] + x[46] + x[47] + x[48] + x[49]
        + x[50] + x[51] + x[52] + x[53] + x[54] + x[55] + x[56] + x[57] + x[58] + x[59] + x[60] + x[61]
        + x[62] + x[63] + x[64] + x[65] + x[66] + x[67] + x[68] + x[69] + x[70] + x[71] + x[72] + x[73]
        + x[74] + x[75] + x[76] + x[77] + x[78] + x[79])
    m.Minimize(t0 + x[80])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
