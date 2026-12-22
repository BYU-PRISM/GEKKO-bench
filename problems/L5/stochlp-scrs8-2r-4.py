"""stochlp-scrs8-2r-4

Set:          L5, Meszaros LP collection
Application:  two-stage stochastic program, deterministic equivalent
Type:         LP, minimize
Solver size:  259 variables (0 integer), 140 equations, 70 slacks
Model:        189 variables, 140 constraints (70 equalities), 551 linear or quadratic nonzeros
Reference:    123.17656468, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       meszaros-stochlp__scrs8-2r-4.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(189)]
    m.Equation(5*x[10] - x[0] == 0)
    m.Equation(-x[1] == 0)
    m.Equation(-x[2] == 0)
    m.Equation(-x[3] == 0)
    m.Equation(5*x[11] - x[4] == 0)
    m.Equation(5*x[12] - x[5] == 0)
    m.Equation(-x[6] == 0)
    m.Equation(-x[7] == 0)
    m.Equation(5*x[13] - x[8] == 0)
    m.Equation(x[0] + x[1] + x[2] + x[3] - x[7] >= 0)
    m.Equation(x[4] + x[5] + 22.5*x[6] + 36*x[7] >= 0)
    m.Equation(0.0657*x[0] + 0.00133*x[5] - 0.2*x[14] == -0.01298)
    m.Equation(0.001*x[4] - 0.2*x[15] == -0.044)
    m.Equation(0.16*x[9] - 0.2*x[16] == 0)
    m.Equation(0.16*x[1] - x[27] - x[28] - x[29] - x[30] - x[31] - x[32] - x[33] - x[34] - x[35] - x[36] <= 0)
    m.Equation(0.11*x[1] - x[8] <= 0)
    m.Equation(0.3*x[6] + x[9] <= 0)
    m.Equation(0.7*x[10] >= 0)
    m.Equation(5*x[27] - x[17] == 0)
    m.Equation(5*x[28] - x[18] == 0)
    m.Equation(5*x[29] - x[19] == 0)
    m.Equation(5*x[30] - x[20] == 0)
    m.Equation(5*x[31] - x[21] == 0)
    m.Equation(5*x[32] - x[22] == 0)
    m.Equation(5*x[33] - x[23] == 0)
    m.Equation(5*x[34] - x[24] == 0)
    m.Equation(5*x[35] - x[25] == 0)
    m.Equation(5*x[36] - x[26] == 0)
    m.Equation(0.844*x[0] - x[37] + 5*x[47] == 0)
    m.Equation(0.844*x[1] - x[38] + 5*x[48] == 0)
    m.Equation(0.844*x[2] - x[39] == 0)
    m.Equation(0.844*x[3] - x[40] == 0)
    m.Equation(0.844*x[4] - x[41] + 5*x[49] == 0)
    m.Equation(0.844*x[5] - x[42] + 5*x[50] == 0)
    m.Equation(0.844*x[6] - x[43] == 0)
    m.Equation(0.844*x[7] - x[44] == 0)
    m.Equation(0.844*x[8] - x[45] + 5*x[51] == 0)
    m.Equation(x[37] + x[38] + x[39] + x[40] - x[44] >= 0.11)
    m.Equation(x[41] + x[42] + 22.5*x[43] + 36*x[44] >= 1.1911)
    m.Equation(0.2*x[14] + 0.0657*x[37] + 0.0013*x[42] - 0.2*x[52] == -0.013)
    m.Equation(0.2*x[15] + 0.001*x[41] - 0.2*x[53] == -0.04)
    m.Equation(0.17*x[1] + 0.062*x[2] + 0.2*x[16] + 0.16*x[46] - 0.2*x[54] == 0)
    m.Equation(0.16*x[38] - 0.016*x[1] - 0.007*x[6] + 0.5*x[48] - x[65] - x[66] - x[67] - x[68] - x[69] - x[70]
        - x[71] - x[72] - x[73] - x[74] <= 0)
    m.Equation(0.11*x[38] - 0.007*x[1] - 0.005*x[6] - x[45] + 0.23*x[48] <= 0)
    m.Equation(0.3*x[43] - x[2] + x[46] <= 0)
    m.Equation(0.7*x[47] - 0.3*x[48] >= 0)
    m.Equation(x[17] - x[55] + 5*x[65] <= 1.5)
    m.Equation(x[18] - x[56] + 5*x[66] <= 1)
    m.Equation(x[19] - x[57] + 5*x[67] <= 1)
    m.Equation(x[20] - x[58] + 5*x[68] <= 1)
    m.Equation(x[21] - x[59] + 5*x[69] <= 1)
    m.Equation(x[22] - x[60] + 5*x[70] <= 1)
    m.Equation(x[23] - x[61] + 5*x[71] <= 1)
    m.Equation(x[24] - x[62] + 5*x[72] <= 1)
    m.Equation(x[25] - x[63] + 5*x[73] <= 1)
    m.Equation(x[26] - x[64] + 5*x[74] <= 1)
    m.Equation(0.844*x[0] - x[75] + 5*x[85] == 0)
    m.Equation(0.844*x[1] - x[76] + 5*x[86] == 0)
    m.Equation(0.844*x[2] - x[77] == 0)
    m.Equation(0.844*x[3] - x[78] == 0)
    m.Equation(0.844*x[4] - x[79] + 5*x[87] == 0)
    m.Equation(0.844*x[5] - x[80] + 5*x[88] == 0)
    m.Equation(0.844*x[6] - x[81] == 0)
    m.Equation(0.844*x[7] - x[82] == 0)
    m.Equation(0.844*x[8] - x[83] + 5*x[89] == 0)
    m.Equation(x[75] + x[76] + x[77] + x[78] - x[82] >= 0.11)
    m.Equation(x[79] + x[80] + 22.5*x[81] + 36*x[82] >= 1.1911)
    m.Equation(0.2*x[14] + 0.0657*x[75] + 0.0013*x[80] - 0.2*x[90] == -0.013)
    m.Equation(0.2*x[15] + 0.001*x[79] - 0.2*x[91] == -0.03)
    m.Equation(0.17*x[1] + 0.062*x[2] + 0.2*x[16] + 0.16*x[84] - 0.2*x[92] == 0)
    m.Equation(0.16*x[76] - 0.016*x[1] - 0.007*x[6] + 0.5*x[86] - x[103] - x[104] - x[105] - x[106] - x[107] - x[108]
        - x[109] - x[110] - x[111] - x[112] <= 0)
    m.Equation(0.11*x[76] - 0.007*x[1] - 0.005*x[6] - x[83] + 0.23*x[86] <= 0)
    m.Equation(0.3*x[81] - x[2] + x[84] <= 0)
    m.Equation(0.7*x[85] - 0.3*x[86] >= 0)
    m.Equation(x[17] - x[93] + 5*x[103] <= 1.5)
    m.Equation(x[18] - x[94] + 5*x[104] <= 1)
    m.Equation(x[19] - x[95] + 5*x[105] <= 1)
    m.Equation(x[20] - x[96] + 5*x[106] <= 1)
    m.Equation(x[21] - x[97] + 5*x[107] <= 1)
    m.Equation(x[22] - x[98] + 5*x[108] <= 1)
    m.Equation(x[23] - x[99] + 5*x[109] <= 1)
    m.Equation(x[24] - x[100] + 5*x[110] <= 1)
    m.Equation(x[25] - x[101] + 5*x[111] <= 1)
    m.Equation(x[26] - x[102] + 5*x[112] <= 1)
    m.Equation(0.844*x[0] - x[113] + 5*x[123] == 0)
    m.Equation(0.844*x[1] - x[114] + 5*x[124] == 0)
    m.Equation(0.844*x[2] - x[115] == 0)
    m.Equation(0.844*x[3] - x[116] == 0)
    m.Equation(0.844*x[4] - x[117] + 5*x[125] == 0)
    m.Equation(0.844*x[5] - x[118] + 5*x[126] == 0)
    m.Equation(0.844*x[6] - x[119] == 0)
    m.Equation(0.844*x[7] - x[120] == 0)
    m.Equation(0.844*x[8] - x[121] + 5*x[127] == 0)
    m.Equation(x[113] + x[114] + x[115] + x[116] - x[120] >= 0.11)
    m.Equation(x[117] + x[118] + 22.5*x[119] + 36*x[120] >= 1.1911)
    m.Equation(0.2*x[14] + 0.0657*x[113] + 0.0013*x[118] - 0.2*x[128] == -0.014)
    m.Equation(0.2*x[15] + 0.001*x[117] - 0.2*x[129] == -0.04)
    m.Equation(0.17*x[1] + 0.062*x[2] + 0.2*x[16] + 0.16*x[122] - 0.2*x[130] == 0)
    m.Equation(0.16*x[114] - 0.016*x[1] - 0.007*x[6] + 0.5*x[124] - x[141] - x[142] - x[143] - x[144] - x[145]
        - x[146] - x[147] - x[148] - x[149] - x[150] <= 0)
    m.Equation(0.11*x[114] - 0.007*x[1] - 0.005*x[6] - x[121] + 0.23*x[124] <= 0)
    m.Equation(0.3*x[119] - x[2] + x[122] <= 0)
    m.Equation(0.7*x[123] - 0.3*x[124] >= 0)
    m.Equation(x[17] - x[131] + 5*x[141] <= 1.5)
    m.Equation(x[18] - x[132] + 5*x[142] <= 1)
    m.Equation(x[19] - x[133] + 5*x[143] <= 1)
    m.Equation(x[20] - x[134] + 5*x[144] <= 1)
    m.Equation(x[21] - x[135] + 5*x[145] <= 1)
    m.Equation(x[22] - x[136] + 5*x[146] <= 1)
    m.Equation(x[23] - x[137] + 5*x[147] <= 1)
    m.Equation(x[24] - x[138] + 5*x[148] <= 1)
    m.Equation(x[25] - x[139] + 5*x[149] <= 1)
    m.Equation(x[26] - x[140] + 5*x[150] <= 1)
    m.Equation(0.844*x[0] - x[151] + 5*x[161] == 0)
    m.Equation(0.844*x[1] - x[152] + 5*x[162] == 0)
    m.Equation(0.844*x[2] - x[153] == 0)
    m.Equation(0.844*x[3] - x[154] == 0)
    m.Equation(0.844*x[4] - x[155] + 5*x[163] == 0)
    m.Equation(0.844*x[5] - x[156] + 5*x[164] == 0)
    m.Equation(0.844*x[6] - x[157] == 0)
    m.Equation(0.844*x[7] - x[158] == 0)
    m.Equation(0.844*x[8] - x[159] + 5*x[165] == 0)
    m.Equation(x[151] + x[152] + x[153] + x[154] - x[158] >= 0.11)
    m.Equation(x[155] + x[156] + 22.5*x[157] + 36*x[158] >= 1.1911)
    m.Equation(0.2*x[14] + 0.0657*x[151] + 0.0013*x[156] - 0.2*x[166] == -0.014)
    m.Equation(0.2*x[15] + 0.001*x[155] - 0.2*x[167] == -0.03)
    m.Equation(0.17*x[1] + 0.062*x[2] + 0.2*x[16] + 0.16*x[160] - 0.2*x[168] == 0)
    m.Equation(0.16*x[152] - 0.016*x[1] - 0.007*x[6] + 0.5*x[162] - x[179] - x[180] - x[181] - x[182] - x[183]
        - x[184] - x[185] - x[186] - x[187] - x[188] <= 0)
    m.Equation(0.11*x[152] - 0.007*x[1] - 0.005*x[6] - x[159] + 0.23*x[162] <= 0)
    m.Equation(0.3*x[157] - x[2] + x[160] <= 0)
    m.Equation(0.7*x[161] - 0.3*x[162] >= 0)
    m.Equation(x[17] - x[169] + 5*x[179] <= 1.5)
    m.Equation(x[18] - x[170] + 5*x[180] <= 1)
    m.Equation(x[19] - x[171] + 5*x[181] <= 1)
    m.Equation(x[20] - x[172] + 5*x[182] <= 1)
    m.Equation(x[21] - x[173] + 5*x[183] <= 1)
    m.Equation(x[22] - x[174] + 5*x[184] <= 1)
    m.Equation(x[23] - x[175] + 5*x[185] <= 1)
    m.Equation(x[24] - x[176] + 5*x[186] <= 1)
    m.Equation(x[25] - x[177] + 5*x[187] <= 1)
    m.Equation(x[26] - x[178] + 5*x[188] <= 1)
    t0 = m.Intermediate(634.54094*x[0] + 185.20865*x[1] + 185.20865*x[2] + 105.4884*x[3] + 12.07882*x[4] + 20.13137*x[5]
        + 112.7357*x[6] + 5305.3823*x[10] + 241.5765*x[27] + 483.153*x[28] + 748.88715*x[29]
        + 990.46365*x[30] + 1215.93505*x[31] + 1425.30135*x[32] + 1610.51*x[33] + 1779.61355*x[34]
        + 1924.55945*x[35] + 2053.40025*x[36] + 98.5*x[37] + 28.75*x[38] + 28.75*x[39] + 16.375*x[40]
        + 1.875*x[41] + 3.125*x[42] + 17.5*x[43] + 823.55615*x[47] + 1098.0752*x[48] + 37.5*x[65]
        + 75*x[66] + 116.25*x[67] + 153.75*x[68] + 188.75*x[69] + 221.25*x[70] + 250*x[71] + 276.25*x[72]
        + 298.75*x[73] + 318.75*x[74] + 98.5*x[75] + 28.75*x[76] + 28.75*x[77] + 16.375*x[78]
        + 1.875*x[79] + 3.125*x[80] + 17.5*x[81] + 823.55615*x[85] + 1098.0752*x[86] + 37.5*x[103]
        + 75*x[104] + 116.25*x[105] + 153.75*x[106] + 188.75*x[107] + 221.25*x[108] + 250*x[109]
        + 276.25*x[110] + 298.75*x[111] + 318.75*x[112] + 98.5*x[113] + 28.75*x[114] + 28.75*x[115]
        + 16.375*x[116] + 1.875*x[117] + 3.125*x[118] + 17.5*x[119] + 823.55615*x[123] + 1098.0752*x[124]
        + 37.5*x[141] + 75*x[142] + 116.25*x[143] + 153.75*x[144] + 188.75*x[145] + 221.25*x[146]
        + 250*x[147] + 276.25*x[148] + 298.75*x[149] + 318.75*x[150] + 98.5*x[151] + 28.75*x[152]
        + 28.75*x[153] + 16.375*x[154] + 1.875*x[155])
    t1 = m.Intermediate(3.125*x[156] + 17.5*x[157] + 823.55615*x[161] + 1098.0752*x[162] + 37.5*x[179] + 75*x[180]
        + 116.25*x[181] + 153.75*x[182] + 188.75*x[183] + 221.25*x[184] + 250*x[185] + 276.25*x[186]
        + 298.75*x[187] + 318.75*x[188])
    m.Minimize(t0 + t1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
