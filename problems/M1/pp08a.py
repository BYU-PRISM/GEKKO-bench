"""pp08a

Set:          M1, MIPLIB 3
Application:  application not documented by the source
Type:         MILP, minimize
Solver size:  312 variables (64 integer), 136 equations, 72 slacks
Model:        240 variables, 136 constraints (64 equalities), 656 linear or quadratic nonzeros
Features:     mixed binary
Reference:    7350.0, optimal (MIPLIB 3 catalogue)
Checked:      model equals the source; same answer
Source:       pp08a.gz
Also in:      M4/pp08a-2003
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(176)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(64)]
    m.Equation(x[56] - x[0] + x[112] == 0)
    m.Equation(x[0] - x[1] - x[56] + x[57] + x[113] == 70)
    m.Equation(x[1] - x[2] - x[57] + x[58] + x[114] == 50)
    m.Equation(x[2] - x[3] - x[58] + x[59] + x[115] == 100)
    m.Equation(x[3] - x[4] - x[59] + x[60] + x[116] == 20)
    m.Equation(x[4] - x[5] - x[60] + x[61] + x[117] == 80)
    m.Equation(x[5] - x[6] - x[61] + x[62] + x[118] == 0)
    m.Equation(x[6] - x[62] + x[119] == 100)
    m.Equation(x[63] - x[7] + x[120] == 20)
    m.Equation(x[7] - x[8] - x[63] + x[64] + x[121] == 40)
    m.Equation(x[8] - x[9] - x[64] + x[65] + x[122] == 50)
    m.Equation(x[9] - x[10] - x[65] + x[66] + x[123] == 10)
    m.Equation(x[10] - x[11] - x[66] + x[67] + x[124] == 30)
    m.Equation(x[11] - x[12] - x[67] + x[68] + x[125] == 0)
    m.Equation(x[12] - x[13] - x[68] + x[69] + x[126] == 40)
    m.Equation(x[13] - x[69] + x[127] == 50)
    m.Equation(x[70] - x[14] + x[128] == 40)
    m.Equation(x[14] - x[15] - x[70] + x[71] + x[129] == 50)
    m.Equation(x[15] - x[16] - x[71] + x[72] + x[130] == 0)
    m.Equation(x[16] - x[17] - x[72] + x[73] + x[131] == 100)
    m.Equation(x[17] - x[18] - x[73] + x[74] + x[132] == 40)
    m.Equation(x[18] - x[19] - x[74] + x[75] + x[133] == 80)
    m.Equation(x[19] - x[20] - x[75] + x[76] + x[134] == 90)
    m.Equation(x[20] - x[76] + x[135] == 160)
    m.Equation(x[77] - x[21] + x[136] == 0)
    m.Equation(x[21] - x[22] - x[77] + x[78] + x[137] == 100)
    m.Equation(x[22] - x[23] - x[78] + x[79] + x[138] == 100)
    m.Equation(x[23] - x[24] - x[79] + x[80] + x[139] == 150)
    m.Equation(x[24] - x[25] - x[80] + x[81] + x[140] == 160)
    m.Equation(x[25] - x[26] - x[81] + x[82] + x[141] == 90)
    m.Equation(x[26] - x[27] - x[82] + x[83] + x[142] == 100)
    m.Equation(x[27] - x[83] + x[143] == 100)
    m.Equation(x[84] - x[28] + x[144] == 50)
    m.Equation(x[28] - x[29] - x[84] + x[85] + x[145] == 0)
    m.Equation(x[29] - x[30] - x[85] + x[86] + x[146] == 20)
    m.Equation(x[30] - x[31] - x[86] + x[87] + x[147] == 40)
    m.Equation(x[31] - x[32] - x[87] + x[88] + x[148] == 10)
    m.Equation(x[32] - x[33] - x[88] + x[89] + x[149] == 10)
    m.Equation(x[33] - x[34] - x[89] + x[90] + x[150] == 20)
    m.Equation(x[34] - x[90] + x[151] == 10)
    m.Equation(x[91] - x[35] + x[152] == 70)
    m.Equation(x[35] - x[36] - x[91] + x[92] + x[153] == 40)
    m.Equation(x[36] - x[37] - x[92] + x[93] + x[154] == 40)
    m.Equation(x[37] - x[38] - x[93] + x[94] + x[155] == 40)
    m.Equation(x[38] - x[39] - x[94] + x[95] + x[156] == 100)
    m.Equation(x[39] - x[40] - x[95] + x[96] + x[157] == 20)
    m.Equation(x[40] - x[41] - x[96] + x[97] + x[158] == 40)
    m.Equation(x[41] - x[97] + x[159] == 50)
    m.Equation(x[98] - x[42] + x[160] == 0)
    m.Equation(x[42] - x[43] - x[98] + x[99] + x[161] == 20)
    m.Equation(x[43] - x[44] - x[99] + x[100] + x[162] == 50)
    m.Equation(x[44] - x[45] - x[100] + x[101] + x[163] == 10)
    m.Equation(x[45] - x[46] - x[101] + x[102] + x[164] == 20)
    m.Equation(x[46] - x[47] - x[102] + x[103] + x[165] == 60)
    m.Equation(x[47] - x[48] - x[103] + x[104] + x[166] == 40)
    m.Equation(x[48] - x[104] + x[167] == 40)
    m.Equation(x[105] - x[49] + x[168] == 10)
    m.Equation(x[49] - x[50] - x[105] + x[106] + x[169] == 20)
    m.Equation(x[50] - x[51] - x[106] + x[107] + x[170] == 0)
    m.Equation(x[51] - x[52] - x[107] + x[108] + x[171] == 0)
    m.Equation(x[52] - x[53] - x[108] + x[109] + x[172] == 10)
    m.Equation(x[53] - x[54] - x[109] + x[110] + x[173] == 10)
    m.Equation(x[54] - x[55] - x[110] + x[111] + x[174] == 20)
    m.Equation(x[55] - x[111] + x[175] == 30)
    m.Equation(x[112] + x[120] + x[128] + x[136] + x[144] + x[152] + x[160] + x[168] <= 350)
    m.Equation(x[113] + x[121] + x[129] + x[137] + x[145] + x[153] + x[161] + x[169] <= 350)
    m.Equation(x[114] + x[122] + x[130] + x[138] + x[146] + x[154] + x[162] + x[170] <= 350)
    m.Equation(x[115] + x[123] + x[131] + x[139] + x[147] + x[155] + x[163] + x[171] <= 400)
    m.Equation(x[116] + x[124] + x[132] + x[140] + x[148] + x[156] + x[164] + x[172] <= 400)
    m.Equation(x[117] + x[125] + x[133] + x[141] + x[149] + x[157] + x[165] + x[173] <= 400)
    m.Equation(x[118] + x[126] + x[134] + x[142] + x[150] + x[158] + x[166] + x[174] <= 400)
    m.Equation(x[119] + x[127] + x[135] + x[143] + x[151] + x[159] + x[167] + x[175] <= 500)
    m.Equation(x[112] - 350*x[176] <= 0)
    m.Equation(x[113] - 350*x[177] <= 0)
    m.Equation(x[114] - 350*x[178] <= 0)
    m.Equation(x[115] - 400*x[179] <= 0)
    m.Equation(x[116] - 400*x[180] <= 0)
    m.Equation(x[117] - 400*x[181] <= 0)
    m.Equation(x[118] - 400*x[182] <= 0)
    m.Equation(x[119] - 420*x[183] <= 0)
    m.Equation(x[120] - 240*x[184] <= 0)
    m.Equation(x[121] - 240*x[185] <= 0)
    m.Equation(x[122] - 240*x[186] <= 0)
    m.Equation(x[123] - 240*x[187] <= 0)
    m.Equation(x[124] - 240*x[188] <= 0)
    m.Equation(x[125] - 240*x[189] <= 0)
    m.Equation(x[126] - 240*x[190] <= 0)
    m.Equation(x[127] - 240*x[191] <= 0)
    m.Equation(x[128] - 350*x[192] <= 0)
    m.Equation(x[129] - 350*x[193] <= 0)
    m.Equation(x[130] - 350*x[194] <= 0)
    m.Equation(x[131] - 400*x[195] <= 0)
    m.Equation(x[132] - 400*x[196] <= 0)
    m.Equation(x[133] - 400*x[197] <= 0)
    m.Equation(x[134] - 400*x[198] <= 0)
    m.Equation(x[135] - 500*x[199] <= 0)
    m.Equation(x[136] - 350*x[200] <= 0)
    m.Equation(x[137] - 350*x[201] <= 0)
    m.Equation(x[138] - 350*x[202] <= 0)
    m.Equation(x[139] - 400*x[203] <= 0)
    m.Equation(x[140] - 400*x[204] <= 0)
    m.Equation(x[141] - 400*x[205] <= 0)
    m.Equation(x[142] - 400*x[206] <= 0)
    m.Equation(x[143] - 500*x[207] <= 0)
    m.Equation(x[144] - 160*x[208] <= 0)
    m.Equation(x[145] - 160*x[209] <= 0)
    m.Equation(x[146] - 160*x[210] <= 0)
    m.Equation(x[147] - 160*x[211] <= 0)
    m.Equation(x[148] - 160*x[212] <= 0)
    m.Equation(x[149] - 160*x[213] <= 0)
    m.Equation(x[150] - 160*x[214] <= 0)
    m.Equation(x[151] - 160*x[215] <= 0)
    m.Equation(x[152] - 350*x[216] <= 0)
    m.Equation(x[153] - 350*x[217] <= 0)
    m.Equation(x[154] - 350*x[218] <= 0)
    m.Equation(x[155] - 400*x[219] <= 0)
    m.Equation(x[156] - 400*x[220] <= 0)
    m.Equation(x[157] - 400*x[221] <= 0)
    m.Equation(x[158] - 400*x[222] <= 0)
    m.Equation(x[159] - 400*x[223] <= 0)
    m.Equation(x[160] - 240*x[224] <= 0)
    m.Equation(x[161] - 240*x[225] <= 0)
    m.Equation(x[162] - 240*x[226] <= 0)
    m.Equation(x[163] - 240*x[227] <= 0)
    m.Equation(x[164] - 240*x[228] <= 0)
    m.Equation(x[165] - 240*x[229] <= 0)
    m.Equation(x[166] - 240*x[230] <= 0)
    m.Equation(x[167] - 240*x[231] <= 0)
    m.Equation(x[168] - 100*x[232] <= 0)
    m.Equation(x[169] - 100*x[233] <= 0)
    m.Equation(x[170] - 100*x[234] <= 0)
    m.Equation(x[171] - 100*x[235] <= 0)
    m.Equation(x[172] - 100*x[236] <= 0)
    m.Equation(x[173] - 100*x[237] <= 0)
    m.Equation(x[174] - 100*x[238] <= 0)
    m.Equation(x[175] - 100*x[239] <= 0)
    t0 = m.Intermediate(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13]
        + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25]
        + x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32] + x[33] + x[34] + x[35] + x[36] + x[37]
        + x[38] + x[39] + x[40] + x[41] + x[42] + x[43] + x[44] + x[45] + x[46] + x[47] + x[48] + x[49]
        + x[50] + x[51] + x[52] + x[53] + x[54] + x[55] + 2*x[56] + 2*x[57] + 2*x[58] + 2*x[59] + 2*x[60]
        + 2*x[61] + 2*x[62] + 2*x[63] + 2*x[64] + 2*x[65] + 2*x[66] + 2*x[67] + 2*x[68] + 2*x[69]
        + 2*x[70] + 2*x[71] + 2*x[72] + 2*x[73] + 2*x[74] + 2*x[75] + 2*x[76] + 2*x[77] + 2*x[78]
        + 2*x[79])
    t1 = m.Intermediate(2*x[80] + 2*x[81] + 2*x[82] + 2*x[83] + 2*x[84] + 2*x[85] + 2*x[86] + 2*x[87] + 2*x[88] + 2*x[89]
        + 2*x[90] + 2*x[91] + 2*x[92] + 2*x[93] + 2*x[94] + 2*x[95] + 2*x[96] + 2*x[97] + 2*x[98]
        + 2*x[99] + 2*x[100] + 2*x[101] + 2*x[102] + 2*x[103] + 2*x[104] + 2*x[105] + 2*x[106] + 2*x[107]
        + 2*x[108] + 2*x[109] + 2*x[110] + 2*x[111] + 100*x[176] + 100*x[177] + 100*x[178] + 100*x[179]
        + 100*x[180] + 100*x[181] + 100*x[182] + 100*x[183] + 200*x[184] + 200*x[185] + 200*x[186]
        + 200*x[187] + 200*x[188] + 200*x[189] + 200*x[190] + 200*x[191] + 200*x[192] + 200*x[193]
        + 200*x[194] + 200*x[195] + 200*x[196] + 200*x[197] + 200*x[198] + 200*x[199] + 300*x[200]
        + 300*x[201] + 300*x[202] + 300*x[203] + 300*x[204] + 300*x[205] + 300*x[206] + 300*x[207]
        + 400*x[208] + 400*x[209] + 400*x[210] + 400*x[211] + 400*x[212] + 400*x[213] + 400*x[214]
        + 400*x[215] + 250*x[216] + 250*x[217] + 250*x[218] + 250*x[219] + 250*x[220] + 250*x[221]
        + 250*x[222] + 250*x[223])
    t2 = m.Intermediate(500*x[224] + 500*x[225] + 500*x[226] + 500*x[227] + 500*x[228] + 500*x[229] + 500*x[230] + 500*x[231]
        + 300*x[232] + 300*x[233] + 300*x[234] + 300*x[235] + 300*x[236] + 300*x[237] + 300*x[238]
        + 300*x[239])
    m.Minimize(t0 + t1 + t2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
