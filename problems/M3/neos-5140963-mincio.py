"""neos-5140963-mincio

Set:          M3, MIPLIB 2017 collection, easy part
Application:  application not documented by the source
Type:         MILP, minimize
Solver size:  352 variables (183 integer), 184 equations, 156 slacks
Model:        196 variables, 184 constraints (28 equalities), 1,017 linear or quadratic nonzeros
Features:     mixed binary
Reference:    14393.0, optimal (MIPLIB 2017 .solu file)
Checked:      model equals the source; not solved in the time limit
Source:       neos-5140963-mincio.mps.gz
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(13)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(183)]
    m.Equation(x[13] + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25]
        + x[26] == 1)
    m.Equation(x[27] + x[28] + x[29] + x[30] + x[31] + x[32] + x[33] + x[34] + x[35] + x[36] + x[37] + x[38] + x[39] == 1)
    m.Equation(x[40] + x[41] + x[42] + x[43] + x[44] + x[45] + x[46] + x[47] + x[48] + x[49] + x[50] + x[51] + x[52] == 1)
    m.Equation(x[53] + x[54] + x[55] + x[56] + x[57] + x[58] + x[59] + x[60] + x[61] + x[62] + x[63] + x[64] + x[65] == 1)
    m.Equation(x[66] + x[67] + x[68] + x[69] + x[70] + x[71] + x[72] + x[73] + x[74] + x[75] + x[76] + x[77] + x[78] == 1)
    m.Equation(x[79] + x[80] + x[81] + x[82] + x[83] + x[84] + x[85] + x[86] + x[87] + x[88] + x[89] + x[90] + x[91] == 1)
    m.Equation(x[92] + x[93] + x[94] + x[95] + x[96] + x[97] + x[98] + x[99] + x[100] + x[101] + x[102] + x[103]
        + x[104] == 1)
    m.Equation(x[105] + x[106] + x[107] + x[108] + x[109] + x[110] + x[111] + x[112] + x[113] + x[114] + x[115]
        + x[116] + x[117] == 1)
    m.Equation(x[118] + x[119] + x[120] + x[121] + x[122] + x[123] + x[124] + x[125] + x[126] + x[127] + x[128]
        + x[129] + x[130] == 1)
    m.Equation(x[131] + x[132] + x[133] + x[134] + x[135] + x[136] + x[137] + x[138] + x[139] + x[140] + x[141]
        + x[142] + x[143] == 1)
    m.Equation(x[144] + x[145] + x[146] + x[147] + x[148] + x[149] + x[150] + x[151] + x[152] + x[153] + x[154]
        + x[155] + x[156] == 1)
    m.Equation(x[157] + x[158] + x[159] + x[160] + x[161] + x[162] + x[163] + x[164] + x[165] + x[166] + x[167]
        + x[168] + x[169] == 1)
    m.Equation(x[170] + x[171] + x[172] + x[173] + x[174] + x[175] + x[176] + x[177] + x[178] + x[179] + x[180]
        + x[181] + x[182] == 1)
    m.Equation(x[183] + x[184] + x[185] + x[186] + x[187] + x[188] + x[189] + x[190] + x[191] + x[192] + x[193]
        + x[194] + x[195] == 1)
    m.Equation(x[13] + x[27] + x[40] + x[53] + x[66] + x[79] + x[92] + x[105] + x[118] + x[131] + x[144] + x[157]
        + x[170] + x[183] == 1)
    m.Equation(x[14] + x[41] + x[54] + x[67] + x[80] + x[93] + x[106] + x[119] + x[132] + x[145] + x[158] + x[171]
        + x[184] == 1)
    m.Equation(x[15] + x[28] + x[55] + x[68] + x[81] + x[94] + x[107] + x[120] + x[133] + x[146] + x[159] + x[172]
        + x[185] == 1)
    m.Equation(x[16] + x[29] + x[42] + x[69] + x[82] + x[95] + x[108] + x[121] + x[134] + x[147] + x[160] + x[173]
        + x[186] == 1)
    m.Equation(x[17] + x[30] + x[43] + x[56] + x[83] + x[96] + x[109] + x[122] + x[135] + x[148] + x[161] + x[174]
        + x[187] == 1)
    m.Equation(x[18] + x[31] + x[44] + x[57] + x[70] + x[97] + x[110] + x[123] + x[136] + x[149] + x[162] + x[175]
        + x[188] == 1)
    m.Equation(x[19] + x[32] + x[45] + x[58] + x[71] + x[84] + x[111] + x[124] + x[137] + x[150] + x[163] + x[176]
        + x[189] == 1)
    m.Equation(x[20] + x[33] + x[46] + x[59] + x[72] + x[85] + x[98] + x[125] + x[138] + x[151] + x[164] + x[177]
        + x[190] == 1)
    m.Equation(x[21] + x[34] + x[47] + x[60] + x[73] + x[86] + x[99] + x[112] + x[139] + x[152] + x[165] + x[178]
        + x[191] == 1)
    m.Equation(x[22] + x[35] + x[48] + x[61] + x[74] + x[87] + x[100] + x[113] + x[126] + x[153] + x[166] + x[179]
        + x[192] == 1)
    m.Equation(x[23] + x[36] + x[49] + x[62] + x[75] + x[88] + x[101] + x[114] + x[127] + x[140] + x[167] + x[180]
        + x[193] == 1)
    m.Equation(x[24] + x[37] + x[50] + x[63] + x[76] + x[89] + x[102] + x[115] + x[128] + x[141] + x[154] + x[181]
        + x[194] == 1)
    m.Equation(x[25] + x[38] + x[51] + x[64] + x[77] + x[90] + x[103] + x[116] + x[129] + x[142] + x[155] + x[168]
        + x[195] == 1)
    m.Equation(x[26] + x[39] + x[52] + x[65] + x[78] + x[91] + x[104] + x[117] + x[130] + x[143] + x[156] + x[169]
        + x[182] == 1)
    m.Equation(x[0] - x[1] + 14*x[28] <= 13)
    m.Equation(x[0] - x[2] + 14*x[29] <= 13)
    m.Equation(x[0] - x[3] + 14*x[30] <= 13)
    m.Equation(x[0] - x[4] + 14*x[31] <= 13)
    m.Equation(x[0] - x[5] + 14*x[32] <= 13)
    m.Equation(x[0] - x[6] + 14*x[33] <= 13)
    m.Equation(x[0] - x[7] + 14*x[34] <= 13)
    m.Equation(x[0] - x[8] + 14*x[35] <= 13)
    m.Equation(x[0] - x[9] + 14*x[36] <= 13)
    m.Equation(x[0] - x[10] + 14*x[37] <= 13)
    m.Equation(x[0] - x[11] + 14*x[38] <= 13)
    m.Equation(x[0] - x[12] + 14*x[39] <= 13)
    m.Equation(x[1] - x[0] + 14*x[41] <= 13)
    m.Equation(x[1] - x[2] + 14*x[42] <= 13)
    m.Equation(x[1] - x[3] + 14*x[43] <= 13)
    m.Equation(x[1] - x[4] + 14*x[44] <= 13)
    m.Equation(x[1] - x[5] + 14*x[45] <= 13)
    m.Equation(x[1] - x[6] + 14*x[46] <= 13)
    m.Equation(x[1] - x[7] + 14*x[47] <= 13)
    m.Equation(x[1] - x[8] + 14*x[48] <= 13)
    m.Equation(x[1] - x[9] + 14*x[49] <= 13)
    m.Equation(x[1] - x[10] + 14*x[50] <= 13)
    m.Equation(x[1] - x[11] + 14*x[51] <= 13)
    m.Equation(x[1] - x[12] + 14*x[52] <= 13)
    m.Equation(x[2] - x[0] + 14*x[54] <= 13)
    m.Equation(x[2] - x[1] + 14*x[55] <= 13)
    m.Equation(x[2] - x[3] + 14*x[56] <= 13)
    m.Equation(x[2] - x[4] + 14*x[57] <= 13)
    m.Equation(x[2] - x[5] + 14*x[58] <= 13)
    m.Equation(x[2] - x[6] + 14*x[59] <= 13)
    m.Equation(x[2] - x[7] + 14*x[60] <= 13)
    m.Equation(x[2] - x[8] + 14*x[61] <= 13)
    m.Equation(x[2] - x[9] + 14*x[62] <= 13)
    m.Equation(x[2] - x[10] + 14*x[63] <= 13)
    m.Equation(x[2] - x[11] + 14*x[64] <= 13)
    m.Equation(x[2] - x[12] + 14*x[65] <= 13)
    m.Equation(x[3] - x[0] + 14*x[67] <= 13)
    m.Equation(x[3] - x[1] + 14*x[68] <= 13)
    m.Equation(x[3] - x[2] + 14*x[69] <= 13)
    m.Equation(x[3] - x[4] + 14*x[70] <= 13)
    m.Equation(x[3] - x[5] + 14*x[71] <= 13)
    m.Equation(x[3] - x[6] + 14*x[72] <= 13)
    m.Equation(x[3] - x[7] + 14*x[73] <= 13)
    m.Equation(x[3] - x[8] + 14*x[74] <= 13)
    m.Equation(x[3] - x[9] + 14*x[75] <= 13)
    m.Equation(x[3] - x[10] + 14*x[76] <= 13)
    m.Equation(x[3] - x[11] + 14*x[77] <= 13)
    m.Equation(x[3] - x[12] + 14*x[78] <= 13)
    m.Equation(x[4] - x[0] + 14*x[80] <= 13)
    m.Equation(x[4] - x[1] + 14*x[81] <= 13)
    m.Equation(x[4] - x[2] + 14*x[82] <= 13)
    m.Equation(x[4] - x[3] + 14*x[83] <= 13)
    m.Equation(x[4] - x[5] + 14*x[84] <= 13)
    m.Equation(x[4] - x[6] + 14*x[85] <= 13)
    m.Equation(x[4] - x[7] + 14*x[86] <= 13)
    m.Equation(x[4] - x[8] + 14*x[87] <= 13)
    m.Equation(x[4] - x[9] + 14*x[88] <= 13)
    m.Equation(x[4] - x[10] + 14*x[89] <= 13)
    m.Equation(x[4] - x[11] + 14*x[90] <= 13)
    m.Equation(x[4] - x[12] + 14*x[91] <= 13)
    m.Equation(x[5] - x[0] + 14*x[93] <= 13)
    m.Equation(x[5] - x[1] + 14*x[94] <= 13)
    m.Equation(x[5] - x[2] + 14*x[95] <= 13)
    m.Equation(x[5] - x[3] + 14*x[96] <= 13)
    m.Equation(x[5] - x[4] + 14*x[97] <= 13)
    m.Equation(x[5] - x[6] + 14*x[98] <= 13)
    m.Equation(x[5] - x[7] + 14*x[99] <= 13)
    m.Equation(x[5] - x[8] + 14*x[100] <= 13)
    m.Equation(x[5] - x[9] + 14*x[101] <= 13)
    m.Equation(x[5] - x[10] + 14*x[102] <= 13)
    m.Equation(x[5] - x[11] + 14*x[103] <= 13)
    m.Equation(x[5] - x[12] + 14*x[104] <= 13)
    m.Equation(x[6] - x[0] + 14*x[106] <= 13)
    m.Equation(x[6] - x[1] + 14*x[107] <= 13)
    m.Equation(x[6] - x[2] + 14*x[108] <= 13)
    m.Equation(x[6] - x[3] + 14*x[109] <= 13)
    m.Equation(x[6] - x[4] + 14*x[110] <= 13)
    m.Equation(x[6] - x[5] + 14*x[111] <= 13)
    m.Equation(x[6] - x[7] + 14*x[112] <= 13)
    m.Equation(x[6] - x[8] + 14*x[113] <= 13)
    m.Equation(x[6] - x[9] + 14*x[114] <= 13)
    m.Equation(x[6] - x[10] + 14*x[115] <= 13)
    m.Equation(x[6] - x[11] + 14*x[116] <= 13)
    m.Equation(x[6] - x[12] + 14*x[117] <= 13)
    m.Equation(x[7] - x[0] + 14*x[119] <= 13)
    m.Equation(x[7] - x[1] + 14*x[120] <= 13)
    m.Equation(x[7] - x[2] + 14*x[121] <= 13)
    m.Equation(x[7] - x[3] + 14*x[122] <= 13)
    m.Equation(x[7] - x[4] + 14*x[123] <= 13)
    m.Equation(x[7] - x[5] + 14*x[124] <= 13)
    m.Equation(x[7] - x[6] + 14*x[125] <= 13)
    m.Equation(x[7] - x[8] + 14*x[126] <= 13)
    m.Equation(x[7] - x[9] + 14*x[127] <= 13)
    m.Equation(x[7] - x[10] + 14*x[128] <= 13)
    m.Equation(x[7] - x[11] + 14*x[129] <= 13)
    m.Equation(x[7] - x[12] + 14*x[130] <= 13)
    m.Equation(x[8] - x[0] + 14*x[132] <= 13)
    m.Equation(x[8] - x[1] + 14*x[133] <= 13)
    m.Equation(x[8] - x[2] + 14*x[134] <= 13)
    m.Equation(x[8] - x[3] + 14*x[135] <= 13)
    m.Equation(x[8] - x[4] + 14*x[136] <= 13)
    m.Equation(x[8] - x[5] + 14*x[137] <= 13)
    m.Equation(x[8] - x[6] + 14*x[138] <= 13)
    m.Equation(x[8] - x[7] + 14*x[139] <= 13)
    m.Equation(x[8] - x[9] + 14*x[140] <= 13)
    m.Equation(x[8] - x[10] + 14*x[141] <= 13)
    m.Equation(x[8] - x[11] + 14*x[142] <= 13)
    m.Equation(x[8] - x[12] + 14*x[143] <= 13)
    m.Equation(x[9] - x[0] + 14*x[145] <= 13)
    m.Equation(x[9] - x[1] + 14*x[146] <= 13)
    m.Equation(x[9] - x[2] + 14*x[147] <= 13)
    m.Equation(x[9] - x[3] + 14*x[148] <= 13)
    m.Equation(x[9] - x[4] + 14*x[149] <= 13)
    m.Equation(x[9] - x[5] + 14*x[150] <= 13)
    m.Equation(x[9] - x[6] + 14*x[151] <= 13)
    m.Equation(x[9] - x[7] + 14*x[152] <= 13)
    m.Equation(x[9] - x[8] + 14*x[153] <= 13)
    m.Equation(x[9] - x[10] + 14*x[154] <= 13)
    m.Equation(x[9] - x[11] + 14*x[155] <= 13)
    m.Equation(x[9] - x[12] + 14*x[156] <= 13)
    m.Equation(x[10] - x[0] + 14*x[158] <= 13)
    m.Equation(x[10] - x[1] + 14*x[159] <= 13)
    m.Equation(x[10] - x[2] + 14*x[160] <= 13)
    m.Equation(x[10] - x[3] + 14*x[161] <= 13)
    m.Equation(x[10] - x[4] + 14*x[162] <= 13)
    m.Equation(x[10] - x[5] + 14*x[163] <= 13)
    m.Equation(x[10] - x[6] + 14*x[164] <= 13)
    m.Equation(x[10] - x[7] + 14*x[165] <= 13)
    m.Equation(x[10] - x[8] + 14*x[166] <= 13)
    m.Equation(x[10] - x[9] + 14*x[167] <= 13)
    m.Equation(x[10] - x[11] + 14*x[168] <= 13)
    m.Equation(x[10] - x[12] + 14*x[169] <= 13)
    m.Equation(x[11] - x[0] + 14*x[171] <= 13)
    m.Equation(x[11] - x[1] + 14*x[172] <= 13)
    m.Equation(x[11] - x[2] + 14*x[173] <= 13)
    m.Equation(x[11] - x[3] + 14*x[174] <= 13)
    m.Equation(x[11] - x[4] + 14*x[175] <= 13)
    m.Equation(x[11] - x[5] + 14*x[176] <= 13)
    m.Equation(x[11] - x[6] + 14*x[177] <= 13)
    m.Equation(x[11] - x[7] + 14*x[178] <= 13)
    m.Equation(x[11] - x[8] + 14*x[179] <= 13)
    m.Equation(x[11] - x[9] + 14*x[180] <= 13)
    m.Equation(x[11] - x[10] + 14*x[181] <= 13)
    m.Equation(x[11] - x[12] + 14*x[182] <= 13)
    m.Equation(x[12] - x[0] + 14*x[184] <= 13)
    m.Equation(x[12] - x[1] + 14*x[185] <= 13)
    m.Equation(x[12] - x[2] + 14*x[186] <= 13)
    m.Equation(x[12] - x[3] + 14*x[187] <= 13)
    m.Equation(x[12] - x[4] + 14*x[188] <= 13)
    m.Equation(x[12] - x[5] + 14*x[189] <= 13)
    m.Equation(x[12] - x[6] + 14*x[190] <= 13)
    m.Equation(x[12] - x[7] + 14*x[191] <= 13)
    m.Equation(x[12] - x[8] + 14*x[192] <= 13)
    m.Equation(x[12] - x[9] + 14*x[193] <= 13)
    m.Equation(x[12] - x[10] + 14*x[194] <= 13)
    m.Equation(x[12] - x[11] + 14*x[195] <= 13)
    t0 = m.Intermediate(99999*x[13] + 2373*x[14] + 3792*x[15] + 4660*x[16] + 5847*x[17] + 5806*x[18] + 5655*x[19] + 5680*x[20]
        + 5742*x[21] + 5804*x[22] + 5172*x[23] + 4471*x[24] + 4672*x[25] + 5573*x[26] + 2373*x[27]
        + 2079*x[28] + 2947*x[29] + 4134*x[30] + 4093*x[31] + 3942*x[32] + 3967*x[33] + 4029*x[34]
        + 4091*x[35] + 3459*x[36] + 2758*x[37] + 2973*x[38] + 3860*x[39] + 3792*x[40] + 2079*x[41]
        + 868*x[42] + 2037*x[43] + 1995*x[44] + 1844*x[45] + 1869*x[46] + 1931*x[47] + 1994*x[48]
        + 1361*x[49] + 660*x[50] + 922*x[51] + 1762*x[52] + 4660*x[53] + 2947*x[54] + 868*x[55]
        + 1437*x[56] + 1395*x[57] + 1237*x[58] + 1269*x[59] + 1331*x[60] + 1394*x[61] + 1164*x[62]
        + 459*x[63] + 761*x[64] + 1551*x[65] + 5847*x[66] + 4134*x[67] + 2037*x[68] + 1437*x[69]
        + 42*x[70] + 276*x[71] + 490*x[72] + 552*x[73] + 615*x[74] + 1340*x[75] + 1423*x[76] + 1492*x[77]
        + 1426*x[78] + 5806*x[79] + 4093*x[80] + 1995*x[81] + 1395*x[82] + 42*x[83] + 234*x[84]
        + 449*x[85] + 511*x[86] + 573*x[87] + 1299*x[88] + 1382*x[89] + 1451*x[90] + 1385*x[91]
        + 5655*x[92])
    t1 = m.Intermediate(3942*x[93] + 1844*x[94] + 1237*x[95] + 276*x[96] + 234*x[97] + 307*x[98] + 369*x[99] + 432*x[100]
        + 1148*x[101] + 1231*x[102] + 1300*x[103] + 1244*x[104] + 5680*x[105] + 3967*x[106] + 1869*x[107]
        + 1269*x[108] + 490*x[109] + 449*x[110] + 307*x[111] + 57*x[112] + 120*x[113] + 881*x[114]
        + 1256*x[115] + 1325*x[116] + 934*x[117] + 5742*x[118] + 4029*x[119] + 1931*x[120] + 1331*x[121]
        + 552*x[122] + 511*x[123] + 369*x[124] + 57*x[125] + 63*x[126] + 884*x[127] + 1317*x[128]
        + 1387*x[129] + 937*x[130] + 5804*x[131] + 4091*x[132] + 1994*x[133] + 1394*x[134] + 615*x[135]
        + 573*x[136] + 432*x[137] + 120*x[138] + 63*x[139] + 924*x[140] + 1380*x[141] + 1449*x[142]
        + 977*x[143] + 5172*x[144] + 3459*x[145] + 1361*x[146] + 1164*x[147] + 1340*x[148] + 1299*x[149]
        + 1148*x[150] + 881*x[151] + 884*x[152] + 924*x[153] + 736*x[154] + 805*x[155] + 414*x[156]
        + 4471*x[157] + 2758*x[158] + 660*x[159] + 459*x[160] + 1423*x[161] + 1382*x[162] + 1231*x[163]
        + 1256*x[164] + 1317*x[165] + 1380*x[166] + 736*x[167] + 302*x[168] + 1149*x[169] + 4672*x[170]
        + 2973*x[171] + 922*x[172])
    t2 = m.Intermediate(761*x[173] + 1492*x[174] + 1451*x[175] + 1300*x[176] + 1325*x[177] + 1387*x[178] + 1449*x[179]
        + 805*x[180] + 302*x[181] + 1218*x[182] + 5573*x[183] + 3860*x[184] + 1762*x[185] + 1551*x[186]
        + 1426*x[187] + 1385*x[188] + 1244*x[189] + 934*x[190] + 937*x[191] + 977*x[192] + 414*x[193]
        + 1149*x[194] + 1218*x[195])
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
