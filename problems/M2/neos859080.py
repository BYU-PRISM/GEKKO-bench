"""neos859080

Set:          M2, MIPLIB 2017 benchmark set
Application:  application not documented by the source
Type:         MILP, minimize
Solver size:  281 variables (160 integer), 160 equations, 121 slacks
Model:        160 variables, 160 constraints (39 equalities), 1,360 linear or quadratic nonzeros
Features:     infeasible; pure binary and integer
Reference:    infeasible (MIPLIB 2017 .solu file)
Checked:      model equals the source; not solved in the time limit
Source:       neos859080.mps.gz
Also in:      L4/neos859080, M3/neos859080
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=10, integer=integer) for _ in range(80)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(80)]
    m.Equation(-x[0] - x[1] - x[2] - x[3] - x[4] - x[5] - x[6] - x[7] - x[8] - x[9] - x[10] - x[11] - x[12] - x[13]
        - x[14] - x[15] - x[16] - x[17] - x[18] - x[19] - x[20] - x[21] - x[22] - x[23] - x[24] - x[25]
        - x[26] - x[27] - x[28] - x[29] - x[30] - x[31] - x[32] - x[33] - x[34] - x[35] - x[36] - x[37]
        - x[38] - x[39] - x[40] - x[41] - x[42] - x[43] - x[44] - x[45] - x[46] - x[47] - x[48] - x[49]
        - x[50] - x[51] - x[52] - x[53] - x[54] - x[55] - x[56] - x[57] - x[58] - x[59] - x[60] - x[61]
        - x[62] - x[63] - x[64] - x[65] - x[66] - x[67] - x[68] - x[69] - x[70] - x[71] - x[72] - x[73]
        - x[74] - x[75] - x[76] - x[77] - x[78] - x[79] <= -1)
    m.Equation(x[80] + x[120] <= 1)
    m.Equation(x[81] + x[121] <= 1)
    m.Equation(x[82] + x[122] <= 1)
    m.Equation(x[83] + x[123] <= 1)
    m.Equation(x[84] + x[124] <= 1)
    m.Equation(x[85] + x[125] <= 1)
    m.Equation(x[86] + x[126] <= 1)
    m.Equation(x[87] + x[127] <= 1)
    m.Equation(x[88] + x[128] <= 1)
    m.Equation(x[89] + x[129] <= 1)
    m.Equation(x[90] + x[130] <= 1)
    m.Equation(x[91] + x[131] <= 1)
    m.Equation(x[92] + x[132] <= 1)
    m.Equation(x[93] + x[133] <= 1)
    m.Equation(x[94] + x[134] <= 1)
    m.Equation(x[95] + x[135] <= 1)
    m.Equation(x[96] + x[136] <= 1)
    m.Equation(x[97] + x[137] <= 1)
    m.Equation(x[98] + x[138] <= 1)
    m.Equation(x[99] + x[139] <= 1)
    m.Equation(x[100] + x[140] <= 1)
    m.Equation(x[101] + x[141] <= 1)
    m.Equation(x[102] + x[142] <= 1)
    m.Equation(x[103] + x[143] <= 1)
    m.Equation(x[104] + x[144] <= 1)
    m.Equation(x[105] + x[145] <= 1)
    m.Equation(x[106] + x[146] <= 1)
    m.Equation(x[107] + x[147] <= 1)
    m.Equation(x[108] + x[148] <= 1)
    m.Equation(x[109] + x[149] <= 1)
    m.Equation(x[110] + x[150] <= 1)
    m.Equation(x[111] + x[151] <= 1)
    m.Equation(x[112] + x[152] <= 1)
    m.Equation(x[113] + x[153] <= 1)
    m.Equation(x[114] + x[154] <= 1)
    m.Equation(x[115] + x[155] <= 1)
    m.Equation(x[116] + x[156] <= 1)
    m.Equation(x[117] + x[157] <= 1)
    m.Equation(x[118] + x[158] <= 1)
    m.Equation(x[119] + x[159] <= 1)
    m.Equation(x[0] - 10*x[80] <= 0)
    m.Equation(x[1] - 10*x[81] <= 0)
    m.Equation(x[2] - 10*x[82] <= 0)
    m.Equation(x[3] - 10*x[83] <= 0)
    m.Equation(x[4] - 10*x[84] <= 0)
    m.Equation(x[5] - 10*x[85] <= 0)
    m.Equation(x[6] - 10*x[86] <= 0)
    m.Equation(x[7] - 10*x[87] <= 0)
    m.Equation(x[8] - 10*x[88] <= 0)
    m.Equation(x[9] - 10*x[89] <= 0)
    m.Equation(x[10] - 10*x[90] <= 0)
    m.Equation(x[11] - 10*x[91] <= 0)
    m.Equation(x[12] - 10*x[92] <= 0)
    m.Equation(x[13] - 10*x[93] <= 0)
    m.Equation(x[14] - 10*x[94] <= 0)
    m.Equation(x[15] - 10*x[95] <= 0)
    m.Equation(x[16] - 10*x[96] <= 0)
    m.Equation(x[17] - 10*x[97] <= 0)
    m.Equation(x[18] - 10*x[98] <= 0)
    m.Equation(x[19] - 10*x[99] <= 0)
    m.Equation(x[20] - 10*x[100] <= 0)
    m.Equation(x[21] - 10*x[101] <= 0)
    m.Equation(x[22] - 10*x[102] <= 0)
    m.Equation(x[23] - 10*x[103] <= 0)
    m.Equation(x[24] - 10*x[104] <= 0)
    m.Equation(x[25] - 10*x[105] <= 0)
    m.Equation(x[26] - 10*x[106] <= 0)
    m.Equation(x[27] - 10*x[107] <= 0)
    m.Equation(x[28] - 10*x[108] <= 0)
    m.Equation(x[29] - 10*x[109] <= 0)
    m.Equation(x[30] - 10*x[110] <= 0)
    m.Equation(x[31] - 10*x[111] <= 0)
    m.Equation(x[32] - 10*x[112] <= 0)
    m.Equation(x[33] - 10*x[113] <= 0)
    m.Equation(x[34] - 10*x[114] <= 0)
    m.Equation(x[35] - 10*x[115] <= 0)
    m.Equation(x[36] - 10*x[116] <= 0)
    m.Equation(x[37] - 10*x[117] <= 0)
    m.Equation(x[38] - 10*x[118] <= 0)
    m.Equation(x[39] - 10*x[119] <= 0)
    m.Equation(x[40] - 10*x[120] <= 0)
    m.Equation(x[41] - 10*x[121] <= 0)
    m.Equation(x[42] - 10*x[122] <= 0)
    m.Equation(x[43] - 10*x[123] <= 0)
    m.Equation(x[44] - 10*x[124] <= 0)
    m.Equation(x[45] - 10*x[125] <= 0)
    m.Equation(x[46] - 10*x[126] <= 0)
    m.Equation(x[47] - 10*x[127] <= 0)
    m.Equation(x[48] - 10*x[128] <= 0)
    m.Equation(x[49] - 10*x[129] <= 0)
    m.Equation(x[50] - 10*x[130] <= 0)
    m.Equation(x[51] - 10*x[131] <= 0)
    m.Equation(x[52] - 10*x[132] <= 0)
    m.Equation(x[53] - 10*x[133] <= 0)
    m.Equation(x[54] - 10*x[134] <= 0)
    m.Equation(x[55] - 10*x[135] <= 0)
    m.Equation(x[56] - 10*x[136] <= 0)
    m.Equation(x[57] - 10*x[137] <= 0)
    m.Equation(x[58] - 10*x[138] <= 0)
    m.Equation(x[59] - 10*x[139] <= 0)
    m.Equation(x[60] - 10*x[140] <= 0)
    m.Equation(x[61] - 10*x[141] <= 0)
    m.Equation(x[62] - 10*x[142] <= 0)
    m.Equation(x[63] - 10*x[143] <= 0)
    m.Equation(x[64] - 10*x[144] <= 0)
    m.Equation(x[65] - 10*x[145] <= 0)
    m.Equation(x[66] - 10*x[146] <= 0)
    m.Equation(x[67] - 10*x[147] <= 0)
    m.Equation(x[68] - 10*x[148] <= 0)
    m.Equation(x[69] - 10*x[149] <= 0)
    m.Equation(x[70] - 10*x[150] <= 0)
    m.Equation(x[71] - 10*x[151] <= 0)
    m.Equation(x[72] - 10*x[152] <= 0)
    m.Equation(x[73] - 10*x[153] <= 0)
    m.Equation(x[74] - 10*x[154] <= 0)
    m.Equation(x[75] - 10*x[155] <= 0)
    m.Equation(x[76] - 10*x[156] <= 0)
    m.Equation(x[77] - 10*x[157] <= 0)
    m.Equation(x[78] - 10*x[158] <= 0)
    m.Equation(x[79] - 10*x[159] <= 0)
    m.Equation(x[0] + x[2] + x[4] + x[6] + x[8] + x[10] + x[12] + x[14] + x[16] + x[18] + x[20] + x[22] + x[24]
        + x[26] + x[28] + x[30] + x[32] + x[34] + x[36] + x[38] - x[40] - x[42] - x[44] - x[46] - x[48]
        - x[50] - x[52] - x[54] - x[56] - x[58] - x[60] - x[62] - x[64] - x[66] - x[68] - x[70] - x[72]
        - x[74] - x[76] - x[78] == 0)
    m.Equation(x[2] + x[4] + x[10] + x[12] + x[18] + x[20] + x[26] + x[28] + x[34] + x[36] - x[42] - x[44] - x[50]
        - x[52] - x[58] - x[60] - x[66] - x[68] - x[74] - x[76] == 0)
    m.Equation(x[4] + x[6] + x[8] + x[10] + x[20] + x[22] + x[24] + x[26] + x[36] + x[38] - x[44] - x[46] - x[48]
        - x[50] - x[60] - x[62] - x[64] - x[66] - x[76] - x[78] == 0)
    m.Equation(x[2] + x[4] + x[6] + x[14] + x[16] + x[24] + x[26] + x[28] + x[34] + x[36] + x[38] - x[42] - x[44]
        - x[46] - x[54] - x[56] - x[64] - x[66] - x[68] - x[74] - x[76] - x[78] == 0)
    m.Equation(x[1] + x[2] + x[4] + x[5] + x[8] + x[9] + x[10] + x[13] + x[14] + x[17] + x[18] + x[21] + x[24] + x[25]
        + x[29] + x[30] + x[32] + x[33] + x[37] + x[38] - x[41] - x[42] - x[44] - x[45] - x[48] - x[49]
        - x[50] - x[53] - x[54] - x[57] - x[58] - x[61] - x[64] - x[65] - x[69] - x[70] - x[72] - x[73]
        - x[77] - x[78] == 0)
    m.Equation(x[6] + x[8] + x[10] + x[14] + x[18] + x[22] + x[24] + x[28] + x[30] + x[36] - x[46] - x[48] - x[50]
        - x[54] - x[58] - x[62] - x[64] - x[68] - x[70] - x[76] == 0)
    m.Equation(x[4] + x[6] + x[8] + x[16] + x[22] + x[24] + x[28] + x[30] + x[34] + x[38] - x[44] - x[46] - x[48]
        - x[56] - x[62] - x[64] - x[68] - x[70] - x[74] - x[78] == 0)
    m.Equation(x[2] + x[10] + x[14] + x[16] + x[18] + x[20] + x[22] + x[24] + x[26] + x[28] + x[30] + x[38] - x[42]
        - x[50] - x[54] - x[56] - x[58] - x[60] - x[62] - x[64] - x[66] - x[68] - x[70] - x[78] == 0)
    m.Equation(x[2] + x[4] + x[6] + x[8] + x[10] + x[12] + x[14] + x[16] + x[18] + x[26] + x[28] + x[32] + x[34]
        + x[36] + x[38] - x[42] - x[44] - x[46] - x[48] - x[50] - x[52] - x[54] - x[56] - x[58] - x[66]
        - x[68] - x[72] - x[74] - x[76] - x[78] == 0)
    m.Equation(x[4] + x[5] + x[6] + x[9] + x[21] + x[24] + x[25] + x[26] + x[28] + x[30] + x[32] + x[37] - x[44]
        - x[45] - x[46] - x[49] - x[61] - x[64] - x[65] - x[66] - x[68] - x[70] - x[72] - x[77] == 0)
    m.Equation(x[4] + x[6] + x[8] + x[9] + x[10] + x[13] + x[17] + x[21] + x[22] + x[24] + x[28] + x[30] + x[32]
        + x[38] - x[44] - x[46] - x[48] - x[49] - x[50] - x[53] - x[57] - x[61] - x[62] - x[64] - x[68]
        - x[70] - x[72] - x[78] == 0)
    m.Equation(x[4] + x[5] + x[6] + x[8] + x[9] + x[10] + x[13] + x[14] + x[16] + x[18] + x[22] + x[26] + x[29]
        + x[33] + x[34] - x[44] - x[45] - x[46] - x[48] - x[49] - x[50] - x[53] - x[54] - x[56] - x[58]
        - x[62] - x[66] - x[69] - x[73] - x[74] == 0)
    m.Equation(x[3] + x[4] + x[5] + x[6] + x[9] + x[11] + x[12] + x[16] + x[17] + x[19] + x[20] + x[21] + x[27]
        + x[29] + x[34] + x[35] + x[36] + x[37] - x[43] - x[44] - x[45] - x[46] - x[49] - x[51] - x[52]
        - x[56] - x[57] - x[59] - x[60] - x[61] - x[67] - x[69] - x[74] - x[75] - x[76] - x[77] == 0)
    m.Equation(x[6] + x[10] + x[12] + x[13] + x[14] + x[17] + x[20] + x[21] + x[22] + x[24] + x[28] + x[29] + x[34]
        + x[36] + x[37] - x[46] - x[50] - x[52] - x[53] - x[54] - x[57] - x[60] - x[61] - x[62] - x[64]
        - x[68] - x[69] - x[74] - x[76] - x[77] == 0)
    m.Equation(x[4] + x[6] + x[9] + x[10] + x[12] + x[13] + x[17] + x[18] + x[26] + x[30] + x[32] + x[33] + x[36]
        + x[38] - x[44] - x[46] - x[49] - x[50] - x[52] - x[53] - x[57] - x[58] - x[66] - x[70] - x[72]
        - x[73] - x[76] - x[78] == 0)
    m.Equation(x[5] + x[12] + x[16] + x[18] + x[20] + x[21] + x[26] + x[29] + x[32] + x[33] + x[34] + x[37] + x[38]
        - x[45] - x[52] - x[56] - x[58] - x[60] - x[61] - x[66] - x[69] - x[72] - x[73] - x[74] - x[77]
        - x[78] == 0)
    m.Equation(x[5] + x[6] + x[8] + x[9] + x[12] + x[13] + x[17] + x[21] + x[22] + x[24] + x[25] + x[26] + x[29]
        + x[32] + x[33] + x[34] + x[36] + x[37] + x[38] - x[45] - x[46] - x[48] - x[49] - x[52] - x[53]
        - x[57] - x[61] - x[62] - x[64] - x[65] - x[66] - x[69] - x[72] - x[73] - x[74] - x[76] - x[77]
        - x[78] == 0)
    m.Equation(x[9] + x[11] + x[13] + x[19] + x[20] + x[22] + x[24] + x[32] + x[34] - x[49] - x[51] - x[53] - x[59]
        - x[60] - x[62] - x[64] - x[72] - x[74] == 0)
    m.Equation(x[6] + x[9] + x[10] + x[13] + x[14] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[24] + x[27]
        + x[30] + x[32] + x[35] - x[46] - x[49] - x[50] - x[53] - x[54] - x[56] - x[57] - x[58] - x[59]
        - x[60] - x[61] - x[64] - x[67] - x[70] - x[72] - x[75] == 0)
    m.Equation(x[8] + x[9] + x[10] + x[11] + x[12] + x[13] + x[14] + x[16] + x[17] + x[19] + x[21] + x[22] + x[24]
        + x[27] + x[29] + x[33] + x[37] + x[38] - x[48] - x[49] - x[50] - x[51] - x[52] - x[53] - x[54]
        - x[56] - x[57] - x[59] - x[61] - x[62] - x[64] - x[67] - x[69] - x[73] - x[77] - x[78] == 0)
    m.Equation(x[7] + x[9] + x[11] + x[13] + x[16] + x[19] + x[22] + x[23] + x[25] + x[28] + x[33] + x[35] + x[39]
        - x[47] - x[49] - x[51] - x[53] - x[56] - x[59] - x[62] - x[63] - x[65] - x[68] - x[73] - x[75]
        - x[79] == 0)
    m.Equation(x[8] + x[13] + x[16] + x[20] + x[21] + x[22] + x[24] + x[25] + x[26] + x[27] + x[29] + x[34] + x[35]
        - x[48] - x[53] - x[56] - x[60] - x[61] - x[62] - x[64] - x[65] - x[66] - x[67] - x[69] - x[74]
        - x[75] == 0)
    m.Equation(x[9] + x[10] + x[13] + x[16] + x[18] + x[19] + x[20] + x[21] + x[24] + x[25] + x[27] + x[30] + x[32]
        + x[34] + x[35] + x[37] + x[38] - x[49] - x[50] - x[53] - x[56] - x[58] - x[59] - x[60] - x[61]
        - x[64] - x[65] - x[67] - x[70] - x[72] - x[74] - x[75] - x[77] - x[78] == 0)
    m.Equation(x[10] + x[11] + x[14] + x[16] + x[20] + x[22] + x[25] + x[28] + x[33] + x[34] + x[37] + x[38] - x[50]
        - x[51] - x[54] - x[56] - x[60] - x[62] - x[65] - x[68] - x[73] - x[74] - x[77] - x[78] == 0)
    m.Equation(x[11] + x[12] + x[13] + x[14] + x[16] + x[17] + x[18] + x[19] + x[22] + x[25] + x[27] + x[28] + x[30]
        + x[32] + x[35] + x[36] + x[38] - x[51] - x[52] - x[53] - x[54] - x[56] - x[57] - x[58] - x[59]
        - x[62] - x[65] - x[67] - x[68] - x[70] - x[72] - x[75] - x[76] - x[78] == 0)
    m.Equation(x[12] + x[18] + x[19] + x[22] + x[23] + x[27] + x[28] + x[32] + x[39] - x[52] - x[58] - x[59] - x[62]
        - x[63] - x[67] - x[68] - x[72] - x[79] == 0)
    m.Equation(x[13] + x[18] + x[19] + x[20] + x[21] + x[26] + x[27] + x[28] + x[29] + x[32] + x[33] + x[34] + x[35]
        + x[36] + x[37] + x[39] - x[53] - x[58] - x[59] - x[60] - x[61] - x[66] - x[67] - x[68] - x[69]
        - x[72] - x[73] - x[74] - x[75] - x[76] - x[77] - x[79] == 0)
    m.Equation(x[14] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[23] + x[24] + x[25] + x[26] + x[27] + x[29]
        + x[30] + x[33] + x[35] + x[36] + x[39] - x[54] - x[56] - x[57] - x[58] - x[59] - x[60] - x[61]
        - x[63] - x[64] - x[65] - x[66] - x[67] - x[69] - x[70] - x[73] - x[75] - x[76] - x[79] == 0)
    m.Equation(x[15] + x[16] + x[18] + x[19] + x[23] + x[24] + x[26] + x[27] + x[32] + x[33] + x[36] + x[39] - x[55]
        - x[56] - x[58] - x[59] - x[63] - x[64] - x[66] - x[67] - x[72] - x[73] - x[76] - x[79] == 0)
    m.Equation(x[17] + x[18] + x[22] + x[24] + x[27] + x[30] + x[32] + x[33] + x[38] - x[57] - x[58] - x[62] - x[64]
        - x[67] - x[70] - x[72] - x[73] - x[78] == 0)
    m.Equation(x[19] + x[21] + x[27] + x[28] + x[30] + x[32] + x[33] + x[34] + x[37] + x[38] + x[39] - x[59] - x[61]
        - x[67] - x[68] - x[70] - x[72] - x[73] - x[74] - x[77] - x[78] - x[79] == 0)
    m.Equation(x[20] + x[21] + x[23] + x[29] + x[33] + x[34] + x[38] - x[60] - x[61] - x[63] - x[69] - x[73] - x[74]
        - x[78] == 0)
    m.Equation(x[22] + x[23] + x[25] + x[27] + x[28] + x[29] + x[33] + x[35] + x[36] + x[37] + x[38] + x[39] - x[62]
        - x[63] - x[65] - x[67] - x[68] - x[69] - x[73] - x[75] - x[76] - x[77] - x[78] - x[79] == 0)
    m.Equation(x[24] + x[25] + x[28] + x[36] + x[37] + x[39] - x[64] - x[65] - x[68] - x[76] - x[77] - x[79] == 0)
    m.Equation(x[26] + x[27] + x[28] + x[30] + x[32] + x[37] + x[38] + x[39] - x[66] - x[67] - x[68] - x[70] - x[72]
        - x[77] - x[78] - x[79] == 0)
    m.Equation(x[29] + x[30] + x[33] + x[35] + x[37] + x[38] + x[39] - x[69] - x[70] - x[73] - x[75] - x[77] - x[78]
        - x[79] == 0)
    m.Equation(x[31] + x[32] + x[33] + x[36] + x[37] + x[39] - x[71] - x[72] - x[73] - x[76] - x[77] - x[79] == 0)
    m.Equation(x[34] + x[35] + x[36] + x[37] - x[74] - x[75] - x[76] - x[77] == 0)
    m.Equation(x[38] + x[39] - x[78] - x[79] == 0)
    m.Minimize(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13]
        + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25]
        + x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32] + x[33] + x[34] + x[35] + x[36] + x[37]
        + x[38] + x[39] + x[40] + x[41] + x[42] + x[43] + x[44] + x[45] + x[46] + x[47] + x[48] + x[49]
        + x[50] + x[51] + x[52] + x[53] + x[54] + x[55] + x[56] + x[57] + x[58] + x[59] + x[60] + x[61]
        + x[62] + x[63] + x[64] + x[65] + x[66] + x[67] + x[68] + x[69] + x[70] + x[71] + x[72] + x[73]
        + x[74] + x[75] + x[76] + x[77] + x[78] + x[79])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
