"""enlight_hard

Set:          M2, MIPLIB 2017 benchmark set
Application:  Lights Out puzzle
Type:         MILP, minimize
Solver size:  200 variables (200 integer), 100 equations, 0 slacks
Model:        200 variables, 100 constraints (100 equalities), 660 linear or quadratic nonzeros
Features:     pure binary and integer; equality constraints only
Reference:    37.0, optimal (MIPLIB 2017 .solu file)
Checked:      model equals the source; not solved in the time limit
Source:       enlight_hard.mps.gz
Also in:      L4/enlight_hard, M3/enlight_hard
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(100)]
    x += [m.Var(0, lb=0, integer=integer) for _ in range(100)]
    m.Equation(x[1] + x[10] + x[11] + x[12] + x[21] - 2*x[100] == 0)
    m.Equation(x[2] + x[11] + x[12] + x[13] + x[22] - 2*x[101] == 0)
    m.Equation(x[3] + x[12] + x[13] + x[14] + x[23] - 2*x[102] == 0)
    m.Equation(x[4] + x[13] + x[14] + x[15] + x[24] - 2*x[103] == 0)
    m.Equation(x[5] + x[14] + x[15] + x[16] + x[25] - 2*x[104] == 0)
    m.Equation(x[6] + x[15] + x[16] + x[17] + x[26] - 2*x[105] == -1)
    m.Equation(x[7] + x[16] + x[17] + x[18] + x[27] - 2*x[106] == 0)
    m.Equation(x[8] + x[17] + x[18] + x[19] + x[28] - 2*x[107] == 0)
    m.Equation(x[11] + x[20] + x[21] + x[22] + x[31] - 2*x[108] == -1)
    m.Equation(x[12] + x[21] + x[22] + x[23] + x[32] - 2*x[109] == 0)
    m.Equation(x[13] + x[22] + x[23] + x[24] + x[33] - 2*x[110] == 0)
    m.Equation(x[14] + x[23] + x[24] + x[25] + x[34] - 2*x[111] == -1)
    m.Equation(x[15] + x[24] + x[25] + x[26] + x[35] - 2*x[112] == -1)
    m.Equation(x[16] + x[25] + x[26] + x[27] + x[36] - 2*x[113] == 0)
    m.Equation(x[17] + x[26] + x[27] + x[28] + x[37] - 2*x[114] == 0)
    m.Equation(x[18] + x[27] + x[28] + x[29] + x[38] - 2*x[115] == 0)
    m.Equation(x[21] + x[30] + x[31] + x[32] + x[41] - 2*x[116] == 0)
    m.Equation(x[22] + x[31] + x[32] + x[33] + x[42] - 2*x[117] == 0)
    m.Equation(x[23] + x[32] + x[33] + x[34] + x[43] - 2*x[118] == 0)
    m.Equation(x[24] + x[33] + x[34] + x[35] + x[44] - 2*x[119] == 0)
    m.Equation(x[25] + x[34] + x[35] + x[36] + x[45] - 2*x[120] == 0)
    m.Equation(x[26] + x[35] + x[36] + x[37] + x[46] - 2*x[121] == 0)
    m.Equation(x[27] + x[36] + x[37] + x[38] + x[47] - 2*x[122] == -1)
    m.Equation(x[28] + x[37] + x[38] + x[39] + x[48] - 2*x[123] == 0)
    m.Equation(x[31] + x[40] + x[41] + x[42] + x[51] - 2*x[124] == 0)
    m.Equation(x[32] + x[41] + x[42] + x[43] + x[52] - 2*x[125] == 0)
    m.Equation(x[33] + x[42] + x[43] + x[44] + x[53] - 2*x[126] == 0)
    m.Equation(x[34] + x[43] + x[44] + x[45] + x[54] - 2*x[127] == 0)
    m.Equation(x[35] + x[44] + x[45] + x[46] + x[55] - 2*x[128] == -1)
    m.Equation(x[36] + x[45] + x[46] + x[47] + x[56] - 2*x[129] == 0)
    m.Equation(x[37] + x[46] + x[47] + x[48] + x[57] - 2*x[130] == 0)
    m.Equation(x[38] + x[47] + x[48] + x[49] + x[58] - 2*x[131] == 0)
    m.Equation(x[41] + x[50] + x[51] + x[52] + x[61] - 2*x[132] == 0)
    m.Equation(x[42] + x[51] + x[52] + x[53] + x[62] - 2*x[133] == -1)
    m.Equation(x[43] + x[52] + x[53] + x[54] + x[63] - 2*x[134] == 0)
    m.Equation(x[44] + x[53] + x[54] + x[55] + x[64] - 2*x[135] == 0)
    m.Equation(x[45] + x[54] + x[55] + x[56] + x[65] - 2*x[136] == 0)
    m.Equation(x[46] + x[55] + x[56] + x[57] + x[66] - 2*x[137] == 0)
    m.Equation(x[47] + x[56] + x[57] + x[58] + x[67] - 2*x[138] == -1)
    m.Equation(x[48] + x[57] + x[58] + x[59] + x[68] - 2*x[139] == 0)
    m.Equation(x[51] + x[60] + x[61] + x[62] + x[71] - 2*x[140] == 0)
    m.Equation(x[52] + x[61] + x[62] + x[63] + x[72] - 2*x[141] == 0)
    m.Equation(x[53] + x[62] + x[63] + x[64] + x[73] - 2*x[142] == -1)
    m.Equation(x[54] + x[63] + x[64] + x[65] + x[74] - 2*x[143] == 0)
    m.Equation(x[55] + x[64] + x[65] + x[66] + x[75] - 2*x[144] == 0)
    m.Equation(x[56] + x[65] + x[66] + x[67] + x[76] - 2*x[145] == -1)
    m.Equation(x[57] + x[66] + x[67] + x[68] + x[77] - 2*x[146] == 0)
    m.Equation(x[58] + x[67] + x[68] + x[69] + x[78] - 2*x[147] == -1)
    m.Equation(x[61] + x[70] + x[71] + x[72] + x[81] - 2*x[148] == 0)
    m.Equation(x[62] + x[71] + x[72] + x[73] + x[82] - 2*x[149] == 0)
    m.Equation(x[63] + x[72] + x[73] + x[74] + x[83] - 2*x[150] == 0)
    m.Equation(x[64] + x[73] + x[74] + x[75] + x[84] - 2*x[151] == -1)
    m.Equation(x[65] + x[74] + x[75] + x[76] + x[85] - 2*x[152] == 0)
    m.Equation(x[66] + x[75] + x[76] + x[77] + x[86] - 2*x[153] == 0)
    m.Equation(x[67] + x[76] + x[77] + x[78] + x[87] - 2*x[154] == -1)
    m.Equation(x[68] + x[77] + x[78] + x[79] + x[88] - 2*x[155] == 0)
    m.Equation(x[71] + x[80] + x[81] + x[82] + x[91] - 2*x[156] == -1)
    m.Equation(x[72] + x[81] + x[82] + x[83] + x[92] - 2*x[157] == 0)
    m.Equation(x[73] + x[82] + x[83] + x[84] + x[93] - 2*x[158] == 0)
    m.Equation(x[74] + x[83] + x[84] + x[85] + x[94] - 2*x[159] == 0)
    m.Equation(x[75] + x[84] + x[85] + x[86] + x[95] - 2*x[160] == 0)
    m.Equation(x[76] + x[85] + x[86] + x[87] + x[96] - 2*x[161] == -1)
    m.Equation(x[77] + x[86] + x[87] + x[88] + x[97] - 2*x[162] == -1)
    m.Equation(x[78] + x[87] + x[88] + x[89] + x[98] - 2*x[163] == 0)
    m.Equation(x[0] + x[1] + x[2] + x[11] - 2*x[164] == 0)
    m.Equation(x[1] + x[2] + x[3] + x[12] - 2*x[165] == 0)
    m.Equation(x[2] + x[3] + x[4] + x[13] - 2*x[166] == 0)
    m.Equation(x[3] + x[4] + x[5] + x[14] - 2*x[167] == 0)
    m.Equation(x[4] + x[5] + x[6] + x[15] - 2*x[168] == 0)
    m.Equation(x[5] + x[6] + x[7] + x[16] - 2*x[169] == 0)
    m.Equation(x[6] + x[7] + x[8] + x[17] - 2*x[170] == -1)
    m.Equation(x[7] + x[8] + x[9] + x[18] - 2*x[171] == 0)
    m.Equation(x[81] + x[90] + x[91] + x[92] - 2*x[172] == 0)
    m.Equation(x[82] + x[91] + x[92] + x[93] - 2*x[173] == -1)
    m.Equation(x[83] + x[92] + x[93] + x[94] - 2*x[174] == -1)
    m.Equation(x[84] + x[93] + x[94] + x[95] - 2*x[175] == -1)
    m.Equation(x[85] + x[94] + x[95] + x[96] - 2*x[176] == 0)
    m.Equation(x[86] + x[95] + x[96] + x[97] - 2*x[177] == -1)
    m.Equation(x[87] + x[96] + x[97] + x[98] - 2*x[178] == 0)
    m.Equation(x[88] + x[97] + x[98] + x[99] - 2*x[179] == -1)
    m.Equation(x[0] + x[10] + x[11] + x[20] - 2*x[180] == 0)
    m.Equation(x[10] + x[20] + x[21] + x[30] - 2*x[181] == 0)
    m.Equation(x[20] + x[30] + x[31] + x[40] - 2*x[182] == 0)
    m.Equation(x[30] + x[40] + x[41] + x[50] - 2*x[183] == -1)
    m.Equation(x[40] + x[50] + x[51] + x[60] - 2*x[184] == 0)
    m.Equation(x[50] + x[60] + x[61] + x[70] - 2*x[185] == 0)
    m.Equation(x[60] + x[70] + x[71] + x[80] - 2*x[186] == -1)
    m.Equation(x[70] + x[80] + x[81] + x[90] - 2*x[187] == 0)
    m.Equation(x[9] + x[18] + x[19] + x[29] - 2*x[188] == 0)
    m.Equation(x[19] + x[28] + x[29] + x[39] - 2*x[189] == -1)
    m.Equation(x[29] + x[38] + x[39] + x[49] - 2*x[190] == 0)
    m.Equation(x[39] + x[48] + x[49] + x[59] - 2*x[191] == 0)
    m.Equation(x[49] + x[58] + x[59] + x[69] - 2*x[192] == 0)
    m.Equation(x[59] + x[68] + x[69] + x[79] - 2*x[193] == 0)
    m.Equation(x[69] + x[78] + x[79] + x[89] - 2*x[194] == -1)
    m.Equation(x[79] + x[88] + x[89] + x[99] - 2*x[195] == -1)
    m.Equation(x[0] + x[1] + x[10] - 2*x[196] == -1)
    m.Equation(x[80] + x[90] + x[91] - 2*x[197] == -1)
    m.Equation(x[8] + x[9] + x[19] - 2*x[198] == 0)
    m.Equation(x[89] + x[98] + x[99] - 2*x[199] == 0)
    t0 = m.Intermediate(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13]
        + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25]
        + x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32] + x[33] + x[34] + x[35] + x[36] + x[37]
        + x[38] + x[39] + x[40] + x[41] + x[42] + x[43] + x[44] + x[45] + x[46] + x[47] + x[48] + x[49]
        + x[50] + x[51] + x[52] + x[53] + x[54] + x[55] + x[56] + x[57] + x[58] + x[59] + x[60] + x[61]
        + x[62] + x[63] + x[64] + x[65] + x[66] + x[67] + x[68] + x[69] + x[70] + x[71] + x[72] + x[73]
        + x[74] + x[75] + x[76] + x[77] + x[78] + x[79])
    t1 = m.Intermediate(x[80] + x[81] + x[82] + x[83] + x[84] + x[85] + x[86] + x[87] + x[88] + x[89] + x[90] + x[91] + x[92]
        + x[93] + x[94] + x[95] + x[96] + x[97] + x[98] + x[99])
    m.Minimize(t0 + t1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
