"""SWITCH-3zone-toy-stochastic-PySP-3-6ts

Set:          IM1, Open Energy Benchmark, MILP
Application:  energy system planning, SWITCH-3zone-toy-stochastic-PySP-3-6ts
Type:         MILP, minimize
Solver size:  998 variables (2 integer), 716 equations, 429 slacks
Model:        569 variables, 716 constraints (287 equalities), 2,316 linear or quadratic nonzeros
Features:     mixed binary; fixed variables; wide coefficient range (2e+06)
Reference:    134640056.66, optimal (Open Energy Benchmark results)
Checked:      model equals the source; same answer
Source:       SWITCH-3zone-toy-stochastic-PySP-3-6ts.mps.gz
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Param(1))
    x.append(m.Param(2))
    x.append(m.Param(1))
    x += [m.Param(2) for _ in range(5)]
    x.append(m.Param(3))
    x.append(m.Param(5))
    x.append(m.Param(2))
    x += [m.Var(0, lb=0, ub=1.5) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(12)]
    x += [m.Var(0, lb=0, ub=1.5) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=2) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=3))
    x.append(m.Var(0, lb=0, ub=2))
    x.append(m.Var(0, lb=0, ub=3))
    x.append(m.Var(0, lb=0, ub=2))
    x.append(m.Var(0, lb=0, ub=4))
    x.append(m.Var(0, lb=0, ub=1))
    x.append(m.Var(0, lb=0, ub=4))
    x.append(m.Var(0, lb=0, ub=1))
    x += [m.Var(0, lb=0) for _ in range(9)]
    x += [m.Var(0, lb=0, ub=0.5) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=0.7) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=2))
    x.append(m.Var(0, lb=0, ub=3))
    x.append(m.Var(0, lb=0, ub=2))
    x.append(m.Var(0, lb=0, ub=3))
    x.append(m.Var(0, lb=0, ub=4))
    x.append(m.Var(0, lb=0, ub=3))
    x.append(m.Var(0, lb=0, ub=4))
    x += [m.Var(0, lb=0, ub=3) for _ in range(3)]
    x += [m.Var(0, lb=0) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=5) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=3) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=3.3) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=0.8))
    x.append(m.Var(0, lb=0, ub=0.4))
    x.append(m.Var(0, lb=0, ub=0.8))
    x.append(m.Var(0, lb=0, ub=0.4))
    x += [m.Var(0, lb=0) for _ in range(325)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(21)]
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0))
    x += [m.Var(0) for _ in range(4)]
    x.append(m.Var(0, lb=0))
    x += [m.Var(0) for _ in range(8)]
    x += [m.Var(0, lb=0) for _ in range(140)]
    m.Equation(x[76] - x[1] <= 0)
    m.Equation(x[77] - x[1] <= 0)
    m.Equation(x[391] - x[2] <= 0)
    m.Equation(x[392] - x[2] <= 0)
    m.Equation(x[78] - x[3] <= 0)
    m.Equation(x[79] - x[3] <= 0)
    m.Equation(x[80] - x[4] <= 0)
    m.Equation(x[81] - x[4] <= 0)
    m.Equation(x[82] - x[5] <= 0)
    m.Equation(x[83] - x[6] <= 0)
    m.Equation(x[84] - x[7] <= 0)
    m.Equation(x[393] - x[8] <= 0)
    m.Equation(x[394] - x[8] <= 0)
    m.Equation(x[85] - x[9] <= 0)
    m.Equation(x[86] - x[10] <= 0)
    m.Equation(x[395] - x[11] <= 0)
    m.Equation(x[396] - x[11] <= 0)
    m.Equation(x[397] - x[12] <= 0)
    m.Equation(x[87] - x[13] <= 0)
    m.Equation(x[88] - x[13] <= 0)
    m.Equation(x[89] - x[14] <= 0)
    m.Equation(x[90] - x[15] <= 0)
    m.Equation(x[91] - x[16] <= 0)
    m.Equation(x[92] - x[16] <= 0)
    m.Equation(x[93] - x[17] <= 0)
    m.Equation(x[94] - x[18] <= 0)
    m.Equation(x[95] - x[19] <= 0)
    m.Equation(x[96] - x[19] <= 0)
    m.Equation(x[97] - x[20] <= 0)
    m.Equation(x[98] - x[21] <= 0)
    m.Equation(x[99] - x[22] <= 0)
    m.Equation(x[100] - x[22] <= 0)
    m.Equation(x[101] - x[23] <= 0)
    m.Equation(x[102] - x[24] <= 0)
    m.Equation(x[103] - x[25] <= 0)
    m.Equation(x[104] - x[25] <= 0)
    m.Equation(x[105] - x[26] <= 0)
    m.Equation(x[106] - x[27] <= 0)
    m.Equation(x[107] - x[27] <= 0)
    m.Equation(x[108] - x[28] <= 0)
    m.Equation(x[109] - x[29] <= 0)
    m.Equation(x[110] - x[29] <= 0)
    m.Equation(x[111] - x[30] <= 0)
    m.Equation(x[112] - x[30] <= 0)
    m.Equation(x[113] - x[31] <= 0)
    m.Equation(x[114] - x[32] <= 0)
    m.Equation(x[115] - x[33] <= 0)
    m.Equation(x[116] - x[33] <= 0)
    m.Equation(x[117] - x[34] <= 0)
    m.Equation(x[118] - x[34] <= 0)
    m.Equation(x[119] - x[35] <= 0)
    m.Equation(x[120] - x[36] <= 0)
    m.Equation(x[121] - x[37] <= 0)
    m.Equation(x[122] - x[37] <= 0)
    m.Equation(x[123] - x[38] <= 0)
    m.Equation(x[124] - x[39] <= 0)
    m.Equation(x[125] - x[39] <= 0)
    m.Equation(x[126] - x[40] <= 0)
    m.Equation(x[127] - x[41] <= 0)
    m.Equation(x[128] - x[41] <= 0)
    m.Equation(x[129] - x[42] <= 0)
    m.Equation(x[130] - x[43] <= 0)
    m.Equation(x[131] - x[44] <= 0)
    m.Equation(x[132] - x[44] <= 0)
    m.Equation(x[133] - x[45] <= 0)
    m.Equation(x[134] - x[46] <= 0)
    m.Equation(x[135] - x[46] <= 0)
    m.Equation(x[136] - x[47] <= 0)
    m.Equation(x[137] - x[48] <= 0)
    m.Equation(x[138] - x[48] <= 0)
    m.Equation(x[139] - x[49] <= 0)
    m.Equation(x[140] - x[50] <= 0)
    m.Equation(x[141] - x[50] <= 0)
    m.Equation(x[142] - x[51] <= 0)
    m.Equation(x[143] - x[51] <= 0)
    m.Equation(x[144] - x[52] <= 0)
    m.Equation(x[145] - x[53] <= 0)
    m.Equation(x[146] - x[54] <= 0)
    m.Equation(x[147] - x[54] <= 0)
    m.Equation(x[148] - x[55] <= 0)
    m.Equation(x[149] - x[55] <= 0)
    m.Equation(x[150] - x[56] <= 0)
    m.Equation(x[151] - x[57] <= 0)
    m.Equation(x[398] - x[58] <= 0)
    m.Equation(x[399] - x[58] <= 0)
    m.Equation(x[400] - x[59] <= 0)
    m.Equation(x[152] - x[60] <= 0)
    m.Equation(x[153] - x[60] <= 0)
    m.Equation(x[154] - x[61] <= 0)
    m.Equation(x[155] - x[62] <= 0)
    m.Equation(x[156] - x[63] <= 0)
    m.Equation(x[157] - x[63] <= 0)
    m.Equation(x[158] - x[64] <= 0)
    m.Equation(x[159] - x[65] <= 0)
    m.Equation(x[160] - x[65] <= 0)
    m.Equation(x[161] - x[66] <= 0)
    m.Equation(x[162] - x[67] <= 0)
    m.Equation(x[163] - x[68] <= 0)
    m.Equation(x[164] - x[68] <= 0)
    m.Equation(x[165] - x[69] <= 0)
    m.Equation(x[166] - x[70] <= 0)
    m.Equation(x[167] - x[70] <= 0)
    m.Equation(x[168] - x[71] <= 0)
    m.Equation(x[169] - x[72] <= 0)
    m.Equation(x[170] - x[72] <= 0)
    m.Equation(x[171] - x[73] <= 0)
    m.Equation(x[172] - x[73] <= 0)
    m.Equation(x[173] - x[74] <= 0)
    m.Equation(x[174] - x[75] <= 0)
    m.Equation(x[76] == 0)
    m.Equation(x[77] == 0)
    m.Equation(x[391] == 0)
    m.Equation(x[392] == 0)
    m.Equation(x[78] == 0)
    m.Equation(x[79] == 0)
    m.Equation(x[80] == 0)
    m.Equation(x[81] == 0)
    m.Equation(x[82] == 0)
    m.Equation(x[83] == 0)
    m.Equation(x[84] == 0)
    m.Equation(x[393] == 0)
    m.Equation(x[394] == 0)
    m.Equation(x[85] == 0)
    m.Equation(x[86] == 0)
    m.Equation(x[395] == 0)
    m.Equation(x[396] == 0)
    m.Equation(x[397] == 0)
    m.Equation(x[87] == 0)
    m.Equation(x[88] == 0)
    m.Equation(x[89] == 0)
    m.Equation(x[90] == 0)
    m.Equation(x[91] == 0)
    m.Equation(x[92] == 0)
    m.Equation(x[93] == 0)
    m.Equation(x[94] == 0)
    m.Equation(x[95] == 0)
    m.Equation(x[96] == 0)
    m.Equation(x[97] == 0)
    m.Equation(x[98] == 0)
    m.Equation(x[99] == 0)
    m.Equation(x[100] == 0)
    m.Equation(x[101] == 0)
    m.Equation(x[102] == 0)
    m.Equation(x[103] == 0)
    m.Equation(x[104] == 0)
    m.Equation(x[105] == 0)
    m.Equation(x[106] == 0)
    m.Equation(x[107] == 0)
    m.Equation(x[108] == 0)
    m.Equation(x[109] == 0)
    m.Equation(x[110] == 0)
    m.Equation(x[111] == 0)
    m.Equation(x[112] == 0)
    m.Equation(x[113] == 0)
    m.Equation(x[114] == 0)
    m.Equation(x[115] == 0)
    m.Equation(x[116] == 0)
    m.Equation(x[117] == 0)
    m.Equation(x[118] == 0)
    m.Equation(x[119] == 0)
    m.Equation(x[120] == 0)
    m.Equation(x[121] == 0)
    m.Equation(x[122] == 0)
    m.Equation(x[123] == 0)
    m.Equation(x[124] == 0)
    m.Equation(x[125] == 0)
    m.Equation(x[126] == 0)
    m.Equation(x[127] == 0)
    m.Equation(x[128] == 0)
    m.Equation(x[129] == 0)
    m.Equation(x[130] == 0)
    m.Equation(x[131] == 0)
    m.Equation(x[132] == 0)
    m.Equation(x[133] == 0)
    m.Equation(x[134] == 0)
    m.Equation(x[135] == 0)
    m.Equation(x[136] == 0)
    m.Equation(x[137] == 0)
    m.Equation(x[138] == 0)
    m.Equation(x[139] == 0)
    m.Equation(x[140] == 0)
    m.Equation(x[141] == 0)
    m.Equation(x[142] == 0)
    m.Equation(x[143] == 0)
    m.Equation(x[144] == 0)
    m.Equation(x[145] == 0)
    m.Equation(x[146] == 0)
    m.Equation(x[147] == 0)
    m.Equation(x[148] == 0)
    m.Equation(x[149] == 0)
    m.Equation(x[150] == 0)
    m.Equation(x[151] == 0)
    m.Equation(x[398] == 0)
    m.Equation(x[399] == 0)
    m.Equation(x[400] == 0)
    m.Equation(x[152] == 0)
    m.Equation(x[153] == 0)
    m.Equation(x[154] == 0)
    m.Equation(x[155] == 0)
    m.Equation(x[156] == 0)
    m.Equation(x[157] == 0)
    m.Equation(x[158] == 0)
    m.Equation(x[159] == 0)
    m.Equation(x[160] == 0)
    m.Equation(x[161] == 0)
    m.Equation(x[162] == 0)
    m.Equation(x[163] == 0)
    m.Equation(x[164] == 0)
    m.Equation(x[165] == 0)
    m.Equation(x[166] == 0)
    m.Equation(x[167] == 0)
    m.Equation(x[168] == 0)
    m.Equation(x[169] == 0)
    m.Equation(x[170] == 0)
    m.Equation(x[171] == 0)
    m.Equation(x[172] == 0)
    m.Equation(x[173] == 0)
    m.Equation(x[174] == 0)
    m.Equation(x[2] + x[11] - x[391] - x[395] <= 1.5)
    m.Equation(x[2] + x[11] + x[12] - x[392] - x[396] - x[397] <= 1.5)
    m.Equation(x[25] - x[103] <= 1.5)
    m.Equation(x[25] + x[26] - x[104] - x[105] <= 1.5)
    m.Equation(x[27] - x[106] <= 2)
    m.Equation(x[27] + x[28] - x[107] - x[108] <= 2)
    m.Equation(x[29] - x[109] <= 3)
    m.Equation(x[29] + x[31] - x[110] - x[113] <= 3)
    m.Equation(x[30] - x[111] <= 2)
    m.Equation(x[30] + x[32] - x[112] - x[114] <= 2)
    m.Equation(x[33] - x[115] <= 4)
    m.Equation(x[33] + x[35] - x[116] - x[119] <= 4)
    m.Equation(x[34] - x[117] <= 1)
    m.Equation(x[34] + x[36] - x[118] - x[120] <= 1)
    m.Equation(x[46] - x[134] <= 0.5)
    m.Equation(x[46] + x[47] - x[135] - x[136] <= 0.5)
    m.Equation(x[48] - x[137] <= 0.7)
    m.Equation(x[48] + x[49] - x[138] - x[139] <= 0.7)
    m.Equation(x[50] - x[140] <= 2)
    m.Equation(x[50] + x[52] - x[141] - x[144] <= 2)
    m.Equation(x[51] - x[142] <= 3)
    m.Equation(x[51] + x[53] - x[143] - x[145] <= 3)
    m.Equation(x[54] - x[146] <= 4)
    m.Equation(x[54] + x[56] - x[147] - x[150] <= 4)
    m.Equation(x[55] - x[148] <= 3)
    m.Equation(x[55] + x[57] - x[149] - x[151] <= 3)
    m.Equation(x[8] + x[58] - x[393] - x[398] <= 3)
    m.Equation(x[8] + x[58] + x[59] - x[394] - x[399] - x[400] <= 3)
    m.Equation(x[10] + x[63] - x[86] - x[156] <= 5)
    m.Equation(x[63] + x[64] - x[157] - x[158] <= 5)
    m.Equation(x[68] - x[163] <= 3)
    m.Equation(x[68] + x[69] - x[164] - x[165] <= 3)
    m.Equation(x[70] - x[166] <= 3.3)
    m.Equation(x[70] + x[71] - x[167] - x[168] <= 3.3)
    m.Equation(x[72] - x[169] <= 0.8)
    m.Equation(x[72] + x[74] - x[170] - x[173] <= 0.8)
    m.Equation(x[73] - x[171] <= 0.4)
    m.Equation(x[73] + x[75] - x[172] - x[174] <= 0.4)
    m.Equation(1000*x[401] - x[21] <= 0)
    m.Equation(1000*x[402] - x[43] <= 0)
    m.Equation(x[21] - 100000*x[401] <= 0)
    m.Equation(x[43] - 100000*x[402] <= 0)
    m.Equation(0.947*x[175] >= 0.7915000000000001)
    m.Equation(0.947*x[177] >= 0.6855000000000002)
    m.Equation(0.947*x[179] >= 1.0035000000000007)
    m.Equation(0.947*x[175] + 0.947*x[176] >= 2.7915)
    m.Equation(0.947*x[177] + 0.947*x[178] >= 2.6855)
    m.Equation(0.947*x[179] + 0.947*x[180] >= 3.0035000000000007)
    m.Equation(x[403] - x[175] <= 5.5)
    m.Equation(x[404] - x[175] <= 5.5)
    m.Equation(x[405] - x[175] <= 5.5)
    m.Equation(x[406] - x[175] <= 5.5)
    m.Equation(x[407] - x[175] <= 5.5)
    m.Equation(x[408] - x[175] <= 5.5)
    m.Equation(x[409] - x[175] - x[176] <= 5.5)
    m.Equation(x[410] - x[177] <= 3.5)
    m.Equation(x[411] - x[177] <= 3.5)
    m.Equation(x[412] - x[177] <= 3.5)
    m.Equation(x[413] - x[177] <= 3.5)
    m.Equation(x[414] - x[177] <= 3.5)
    m.Equation(x[415] - x[177] <= 3.5)
    m.Equation(x[416] - x[177] - x[178] <= 3.5)
    m.Equation(x[417] - x[179] <= 9.5)
    m.Equation(x[418] - x[179] <= 9.5)
    m.Equation(x[419] - x[179] <= 9.5)
    m.Equation(x[420] - x[179] <= 9.5)
    m.Equation(x[421] - x[179] <= 9.5)
    m.Equation(x[422] - x[179] <= 9.5)
    m.Equation(x[423] - x[179] - x[180] <= 9.5)
    m.Equation(x[185] - x[424] == 0)
    m.Equation(x[186] - x[424] == 0)
    m.Equation(x[187] - x[424] == 0)
    m.Equation(x[188] - x[424] == 0)
    m.Equation(x[189] - x[424] == 0)
    m.Equation(x[190] - x[424] == 0)
    m.Equation(x[191] - x[425] == 0)
    m.Equation(x[426] - x[427] == 0)
    m.Equation(x[222] - x[428] == 0)
    m.Equation(x[223] - x[428] == 0)
    m.Equation(x[224] - x[428] == 0)
    m.Equation(x[225] - x[428] == 0)
    m.Equation(x[226] - x[428] == 0)
    m.Equation(x[227] - x[428] == 0)
    m.Equation(x[228] - x[429] == 0)
    m.Equation(x[229] - x[430] == 0)
    m.Equation(x[431] - x[432] == 0)
    m.Equation(x[257] - x[433] == 0)
    m.Equation(x[258] - x[433] == 0)
    m.Equation(x[259] - x[433] == 0)
    m.Equation(x[260] - x[433] == 0)
    m.Equation(x[261] - x[433] == 0)
    m.Equation(x[262] - x[433] == 0)
    m.Equation(x[263] - x[434] == 0)
    m.Equation(x[264] - x[435] == 0)
    m.Equation(x[265] - x[435] == 0)
    m.Equation(x[266] - x[435] == 0)
    m.Equation(x[267] - x[435] == 0)
    m.Equation(x[268] - x[435] == 0)
    m.Equation(x[269] - x[435] == 0)
    m.Equation(x[270] - x[436] == 0)
    m.Equation(x[286] - x[437] == 0)
    m.Equation(x[287] - x[437] == 0)
    m.Equation(x[288] - x[437] == 0)
    m.Equation(x[289] - x[437] == 0)
    m.Equation(x[290] - x[437] == 0)
    m.Equation(x[291] - x[437] == 0)
    m.Equation(x[292] - x[438] == 0)
    m.Equation(x[293] - x[439] == 0)
    m.Equation(x[185] - 0.96858075*x[2] - 0.96858075*x[11] + 0.96858075*x[391] + 0.96858075*x[395] <= 0)
    m.Equation(x[186] - 0.96858075*x[2] - 0.96858075*x[11] + 0.96858075*x[391] + 0.96858075*x[395] <= 0)
    m.Equation(x[187] - 0.96858075*x[2] - 0.96858075*x[11] + 0.96858075*x[391] + 0.96858075*x[395] <= 0)
    m.Equation(x[188] - 0.96858075*x[2] - 0.96858075*x[11] + 0.96858075*x[391] + 0.96858075*x[395] <= 0)
    m.Equation(x[189] - 0.96858075*x[2] - 0.96858075*x[11] + 0.96858075*x[391] + 0.96858075*x[395] <= 0)
    m.Equation(x[190] - 0.96858075*x[2] - 0.96858075*x[11] + 0.96858075*x[391] + 0.96858075*x[395] <= 0)
    m.Equation(x[191] - 0.96858075*x[2] - 0.96858075*x[11] - 0.96858075*x[12] + 0.96858075*x[392] + 0.96858075*x[396]
        + 0.96858075*x[397] <= 0)
    m.Equation(0.88*x[87] - 0.88*x[13] + x[192] <= 0)
    m.Equation(0.88*x[87] - 0.88*x[13] + x[193] <= 0)
    m.Equation(0.88*x[87] - 0.88*x[13] + x[194] <= 0)
    m.Equation(0.88*x[87] - 0.88*x[13] + x[195] <= 0)
    m.Equation(0.88*x[87] - 0.88*x[13] + x[196] <= 0)
    m.Equation(0.88*x[87] - 0.88*x[13] + x[197] <= 0)
    m.Equation(0.88*x[88] - 0.88*x[13] - 0.88*x[14] + 0.88*x[89] + x[198] <= 0)
    m.Equation(0.88*x[90] - 0.88*x[15] + x[199] <= 0)
    m.Equation(0.9*x[76] - 0.9*x[1] + x[200] <= 0)
    m.Equation(0.9*x[76] - 0.9*x[1] + x[201] <= 0)
    m.Equation(0.9*x[76] - 0.9*x[1] + x[202] <= 0)
    m.Equation(0.9*x[76] - 0.9*x[1] + x[203] <= 0)
    m.Equation(0.9*x[76] - 0.9*x[1] + x[204] <= 0)
    m.Equation(0.9*x[76] - 0.9*x[1] + x[205] <= 0)
    m.Equation(0.9*x[77] - 0.9*x[1] + x[206] <= 0)
    m.Equation(0.94*x[78] - 0.94*x[3] - 0.94*x[16] + 0.94*x[91] + x[207] <= 0)
    m.Equation(0.94*x[78] - 0.94*x[3] - 0.94*x[16] + 0.94*x[91] + x[208] <= 0)
    m.Equation(0.94*x[78] - 0.94*x[3] - 0.94*x[16] + 0.94*x[91] + x[209] <= 0)
    m.Equation(0.94*x[78] - 0.94*x[3] - 0.94*x[16] + 0.94*x[91] + x[210] <= 0)
    m.Equation(0.94*x[78] - 0.94*x[3] - 0.94*x[16] + 0.94*x[91] + x[211] <= 0)
    m.Equation(0.94*x[78] - 0.94*x[3] - 0.94*x[16] + 0.94*x[91] + x[212] <= 0)
    m.Equation(0.94*x[79] - 0.94*x[3] - 0.94*x[16] - 0.94*x[17] + 0.94*x[92] + 0.94*x[93] + x[213] <= 0)
    m.Equation(0.94*x[94] - 0.94*x[18] + x[214] <= 0)
    m.Equation(0.94*x[80] - 0.94*x[4] - 0.94*x[19] + 0.94*x[95] + x[215] <= 0)
    m.Equation(0.94*x[80] - 0.94*x[4] - 0.94*x[19] + 0.94*x[95] + x[216] <= 0)
    m.Equation(0.94*x[80] - 0.94*x[4] - 0.94*x[19] + 0.94*x[95] + x[217] <= 0)
    m.Equation(0.94*x[80] - 0.94*x[4] - 0.94*x[19] + 0.94*x[95] + x[218] <= 0)
    m.Equation(0.94*x[80] - 0.94*x[4] - 0.94*x[19] + 0.94*x[95] + x[219] <= 0)
    m.Equation(0.94*x[80] - 0.94*x[4] - 0.94*x[19] + 0.94*x[95] + x[220] <= 0)
    m.Equation(0.94*x[81] - 0.94*x[4] - 0.94*x[19] - 0.94*x[20] + 0.94*x[96] + 0.94*x[97] + x[221] <= 0)
    m.Equation(0.9023999999999999*x[98] - 0.9023999999999999*x[21] + x[426] <= 0)
    m.Equation(0.84084*x[99] - 0.84084*x[22] + x[222] <= 0)
    m.Equation(0.84084*x[99] - 0.84084*x[22] + x[223] <= 0)
    m.Equation(0.84084*x[99] - 0.84084*x[22] + x[224] <= 0)
    m.Equation(0.84084*x[99] - 0.84084*x[22] + x[225] <= 0)
    m.Equation(0.84084*x[99] - 0.84084*x[22] + x[226] <= 0)
    m.Equation(0.84084*x[99] - 0.84084*x[22] + x[227] <= 0)
    m.Equation(0.84084*x[100] - 0.84084*x[22] - 0.84084*x[23] + 0.84084*x[101] + x[228] <= 0)
    m.Equation(0.84084*x[102] - 0.84084*x[24] + x[229] <= 0)
    m.Equation(x[440] <= 0)
    m.Equation(0.539*x[103] - 0.539*x[25] + x[441] <= 0)
    m.Equation(x[442] <= 0)
    m.Equation(0.588*x[103] - 0.588*x[25] + x[443] <= 0)
    m.Equation(x[444] <= 0)
    m.Equation(0.7056*x[103] - 0.7056*x[25] + x[445] <= 0)
    m.Equation(0.3234*x[104] - 0.3234*x[25] - 0.3234*x[26] + 0.3234*x[105] + x[446] <= 0)
    m.Equation(x[447] <= 0)
    m.Equation(0.637*x[106] - 0.637*x[27] + x[448] <= 0)
    m.Equation(x[449] <= 0)
    m.Equation(0.6468*x[106] - 0.6468*x[27] + x[450] <= 0)
    m.Equation(x[451] <= 0)
    m.Equation(0.7153999999999999*x[106] - 0.7153999999999999*x[27] + x[452] <= 0)
    m.Equation(0.3724*x[107] - 0.3724*x[27] - 0.3724*x[28] + 0.3724*x[108] + x[453] <= 0)
    m.Equation(x[454] <= 0)
    m.Equation(0.5488000000000001*x[109] - 0.5488000000000001*x[29] + x[455] <= 0)
    m.Equation(x[456] <= 0)
    m.Equation(0.6076*x[109] - 0.6076*x[29] + x[457] <= 0)
    m.Equation(x[458] <= 0)
    m.Equation(0.7153999999999999*x[109] - 0.7153999999999999*x[29] + x[459] <= 0)
    m.Equation(0.4018*x[110] - 0.4018*x[29] - 0.4018*x[31] + 0.4018*x[113] + x[460] <= 0)
    m.Equation(x[461] <= 0)
    m.Equation(0.588*x[111] - 0.588*x[30] + x[462] <= 0)
    m.Equation(x[463] <= 0)
    m.Equation(0.5978*x[111] - 0.5978*x[30] + x[464] <= 0)
    m.Equation(x[465] <= 0)
    m.Equation(0.7938000000000001*x[111] - 0.7938000000000001*x[30] + x[466] <= 0)
    m.Equation(0.3528*x[112] - 0.3528*x[30] - 0.3528*x[32] + 0.3528*x[114] + x[467] <= 0)
    m.Equation(0.5963999999999999*x[115] - 0.5963999999999999*x[33] + x[468] <= 0)
    m.Equation(0.29819999999999997*x[115] - 0.29819999999999997*x[33] + x[469] <= 0)
    m.Equation(0.6461*x[115] - 0.6461*x[33] + x[470] <= 0)
    m.Equation(0.41747999999999996*x[115] - 0.41747999999999996*x[33] + x[471] <= 0)
    m.Equation(0.11928*x[115] - 0.11928*x[33] + x[472] <= 0)
    m.Equation(0.0497*x[115] - 0.0497*x[33] + x[473] <= 0)
    m.Equation(0.7952*x[116] - 0.7952*x[33] - 0.7952*x[35] + 0.7952*x[119] + x[474] <= 0)
    m.Equation(0.6759200000000001*x[117] - 0.6759200000000001*x[34] + x[475] <= 0)
    m.Equation(0.32802000000000003*x[117] - 0.32802000000000003*x[34] + x[476] <= 0)
    m.Equation(0.7057399999999999*x[117] - 0.7057399999999999*x[34] + x[477] <= 0)
    m.Equation(0.45724000000000004*x[117] - 0.45724000000000004*x[34] + x[478] <= 0)
    m.Equation(0.16898000000000002*x[117] - 0.16898000000000002*x[34] + x[479] <= 0)
    m.Equation(0.12922*x[117] - 0.12922*x[34] + x[480] <= 0)
    m.Equation(0.86478*x[118] - 0.86478*x[34] - 0.86478*x[36] + 0.86478*x[120] + x[481] <= 0)
    m.Equation(0.88*x[121] - 0.88*x[37] + x[230] <= 0)
    m.Equation(0.88*x[121] - 0.88*x[37] + x[231] <= 0)
    m.Equation(0.88*x[121] - 0.88*x[37] + x[232] <= 0)
    m.Equation(0.88*x[121] - 0.88*x[37] + x[233] <= 0)
    m.Equation(0.88*x[121] - 0.88*x[37] + x[234] <= 0)
    m.Equation(0.88*x[121] - 0.88*x[37] + x[235] <= 0)
    m.Equation(0.88*x[122] - 0.88*x[37] - 0.88*x[38] + 0.88*x[123] + x[236] <= 0)
    m.Equation(0.9*x[82] - 0.9*x[5] + x[237] <= 0)
    m.Equation(0.9*x[82] - 0.9*x[5] + x[238] <= 0)
    m.Equation(0.9*x[82] - 0.9*x[5] + x[239] <= 0)
    m.Equation(0.9*x[82] - 0.9*x[5] + x[240] <= 0)
    m.Equation(0.9*x[82] - 0.9*x[5] + x[241] <= 0)
    m.Equation(0.9*x[82] - 0.9*x[5] + x[242] <= 0)
    m.Equation(0.94*x[83] - 0.94*x[6] - 0.94*x[39] + 0.94*x[124] + x[243] <= 0)
    m.Equation(0.94*x[83] - 0.94*x[6] - 0.94*x[39] + 0.94*x[124] + x[244] <= 0)
    m.Equation(0.94*x[83] - 0.94*x[6] - 0.94*x[39] + 0.94*x[124] + x[245] <= 0)
    m.Equation(0.94*x[83] - 0.94*x[6] - 0.94*x[39] + 0.94*x[124] + x[246] <= 0)
    m.Equation(0.94*x[83] - 0.94*x[6] - 0.94*x[39] + 0.94*x[124] + x[247] <= 0)
    m.Equation(0.94*x[83] - 0.94*x[6] - 0.94*x[39] + 0.94*x[124] + x[248] <= 0)
    m.Equation(0.94*x[125] - 0.94*x[39] - 0.94*x[40] + 0.94*x[126] + x[249] <= 0)
    m.Equation(0.94*x[84] - 0.94*x[7] - 0.94*x[41] + 0.94*x[127] + x[250] <= 0)
    m.Equation(0.94*x[84] - 0.94*x[7] - 0.94*x[41] + 0.94*x[127] + x[251] <= 0)
    m.Equation(0.94*x[84] - 0.94*x[7] - 0.94*x[41] + 0.94*x[127] + x[252] <= 0)
    m.Equation(0.94*x[84] - 0.94*x[7] - 0.94*x[41] + 0.94*x[127] + x[253] <= 0)
    m.Equation(0.94*x[84] - 0.94*x[7] - 0.94*x[41] + 0.94*x[127] + x[254] <= 0)
    m.Equation(0.94*x[84] - 0.94*x[7] - 0.94*x[41] + 0.94*x[127] + x[255] <= 0)
    m.Equation(0.94*x[128] - 0.94*x[41] - 0.94*x[42] + 0.94*x[129] + x[256] <= 0)
    m.Equation(0.9023999999999999*x[130] - 0.9023999999999999*x[43] + x[431] <= 0)
    m.Equation(0.84084*x[131] - 0.84084*x[44] + x[257] <= 0)
    m.Equation(0.84084*x[131] - 0.84084*x[44] + x[258] <= 0)
    m.Equation(0.84084*x[131] - 0.84084*x[44] + x[259] <= 0)
    m.Equation(0.84084*x[131] - 0.84084*x[44] + x[260] <= 0)
    m.Equation(0.84084*x[131] - 0.84084*x[44] + x[261] <= 0)
    m.Equation(0.84084*x[131] - 0.84084*x[44] + x[262] <= 0)
    m.Equation(0.84084*x[132] - 0.84084*x[44] - 0.84084*x[45] + 0.84084*x[133] + x[263] <= 0)
    m.Equation(x[482] <= 0)
    m.Equation(0.5781999999999999*x[134] - 0.5781999999999999*x[46] + x[483] <= 0)
    m.Equation(x[484] <= 0)
    m.Equation(0.6272*x[134] - 0.6272*x[46] + x[485] <= 0)
    m.Equation(x[486] <= 0)
    m.Equation(0.7252*x[134] - 0.7252*x[46] + x[487] <= 0)
    m.Equation(0.3332*x[135] - 0.3332*x[46] - 0.3332*x[47] + 0.3332*x[136] + x[488] <= 0)
    m.Equation(x[489] <= 0)
    m.Equation(0.5978*x[137] - 0.5978*x[48] + x[490] <= 0)
    m.Equation(x[491] <= 0)
    m.Equation(0.6468*x[137] - 0.6468*x[48] + x[492] <= 0)
    m.Equation(x[493] <= 0)
    m.Equation(0.7252*x[137] - 0.7252*x[48] + x[494] <= 0)
    m.Equation(0.392*x[138] - 0.392*x[48] - 0.392*x[49] + 0.392*x[139] + x[495] <= 0)
    m.Equation(x[496] <= 0)
    m.Equation(0.5978*x[140] - 0.5978*x[50] + x[497] <= 0)
    m.Equation(x[498] <= 0)
    m.Equation(0.6272*x[140] - 0.6272*x[50] + x[499] <= 0)
    m.Equation(x[500] <= 0)
    m.Equation(0.7742*x[140] - 0.7742*x[50] + x[501] <= 0)
    m.Equation(0.3822*x[141] - 0.3822*x[50] - 0.3822*x[52] + 0.3822*x[144] + x[502] <= 0)
    m.Equation(x[503] <= 0)
    m.Equation(0.6272*x[142] - 0.6272*x[51] + x[504] <= 0)
    m.Equation(x[505] <= 0)
    m.Equation(0.6664*x[142] - 0.6664*x[51] + x[506] <= 0)
    m.Equation(x[507] <= 0)
    m.Equation(0.7056*x[142] - 0.7056*x[51] + x[508] <= 0)
    m.Equation(0.4018*x[143] - 0.4018*x[51] - 0.4018*x[53] + 0.4018*x[145] + x[509] <= 0)
    m.Equation(0.6560400000000001*x[146] - 0.6560400000000001*x[54] + x[510] <= 0)
    m.Equation(0.3976*x[146] - 0.3976*x[54] + x[511] <= 0)
    m.Equation(0.7256199999999999*x[146] - 0.7256199999999999*x[54] + x[512] <= 0)
    m.Equation(0.497*x[146] - 0.497*x[54] + x[513] <= 0)
    m.Equation(0.21868*x[146] - 0.21868*x[54] + x[514] <= 0)
    m.Equation(0.0497*x[146] - 0.0497*x[54] + x[515] <= 0)
    m.Equation(0.7952*x[147] - 0.7952*x[54] - 0.7952*x[56] + 0.7952*x[150] + x[516] <= 0)
    m.Equation(0.6162799999999999*x[148] - 0.6162799999999999*x[55] + x[517] <= 0)
    m.Equation(0.35784*x[148] - 0.35784*x[55] + x[518] <= 0)
    m.Equation(0.6560400000000001*x[148] - 0.6560400000000001*x[55] + x[519] <= 0)
    m.Equation(0.47712*x[148] - 0.47712*x[55] + x[520] <= 0)
    m.Equation(0.13916*x[148] - 0.13916*x[55] + x[521] <= 0)
    m.Equation(0.0497*x[148] - 0.0497*x[55] + x[522] <= 0)
    m.Equation(0.8548399999999999*x[149] - 0.8548399999999999*x[55] - 0.8548399999999999*x[57]
        + 0.8548399999999999*x[151] + x[523] <= 0)
    m.Equation(x[264] - 0.96858075*x[8] - 0.96858075*x[58] + 0.96858075*x[393] + 0.96858075*x[398] <= 0)
    m.Equation(x[265] - 0.96858075*x[8] - 0.96858075*x[58] + 0.96858075*x[393] + 0.96858075*x[398] <= 0)
    m.Equation(x[266] - 0.96858075*x[8] - 0.96858075*x[58] + 0.96858075*x[393] + 0.96858075*x[398] <= 0)
    m.Equation(x[267] - 0.96858075*x[8] - 0.96858075*x[58] + 0.96858075*x[393] + 0.96858075*x[398] <= 0)
    m.Equation(x[268] - 0.96858075*x[8] - 0.96858075*x[58] + 0.96858075*x[393] + 0.96858075*x[398] <= 0)
    m.Equation(x[269] - 0.96858075*x[8] - 0.96858075*x[58] + 0.96858075*x[393] + 0.96858075*x[398] <= 0)
    m.Equation(x[270] - 0.96858075*x[8] - 0.96858075*x[58] - 0.96858075*x[59] + 0.96858075*x[394] + 0.96858075*x[399]
        + 0.96858075*x[400] <= 0)
    m.Equation(0.94*x[85] - 0.94*x[9] - 0.94*x[60] + 0.94*x[152] + x[271] <= 0)
    m.Equation(0.94*x[85] - 0.94*x[9] - 0.94*x[60] + 0.94*x[152] + x[272] <= 0)
    m.Equation(0.94*x[85] - 0.94*x[9] - 0.94*x[60] + 0.94*x[152] + x[273] <= 0)
    m.Equation(0.94*x[85] - 0.94*x[9] - 0.94*x[60] + 0.94*x[152] + x[274] <= 0)
    m.Equation(0.94*x[85] - 0.94*x[9] - 0.94*x[60] + 0.94*x[152] + x[275] <= 0)
    m.Equation(0.94*x[85] - 0.94*x[9] - 0.94*x[60] + 0.94*x[152] + x[276] <= 0)
    m.Equation(0.94*x[153] - 0.94*x[60] - 0.94*x[61] + 0.94*x[154] + x[277] <= 0)
    m.Equation(0.94*x[155] - 0.94*x[62] + x[278] <= 0)
    m.Equation(0.94*x[86] - 0.94*x[10] - 0.94*x[63] + 0.94*x[156] + x[279] <= 0)
    m.Equation(0.94*x[86] - 0.94*x[10] - 0.94*x[63] + 0.94*x[156] + x[280] <= 0)
    m.Equation(0.94*x[86] - 0.94*x[10] - 0.94*x[63] + 0.94*x[156] + x[281] <= 0)
    m.Equation(0.94*x[86] - 0.94*x[10] - 0.94*x[63] + 0.94*x[156] + x[282] <= 0)
    m.Equation(0.94*x[86] - 0.94*x[10] - 0.94*x[63] + 0.94*x[156] + x[283] <= 0)
    m.Equation(0.94*x[86] - 0.94*x[10] - 0.94*x[63] + 0.94*x[156] + x[284] <= 0)
    m.Equation(0.94*x[157] - 0.94*x[63] - 0.94*x[64] + 0.94*x[158] + x[285] <= 0)
    m.Equation(0.84084*x[159] - 0.84084*x[65] + x[286] <= 0)
    m.Equation(0.84084*x[159] - 0.84084*x[65] + x[287] <= 0)
    m.Equation(0.84084*x[159] - 0.84084*x[65] + x[288] <= 0)
    m.Equation(0.84084*x[159] - 0.84084*x[65] + x[289] <= 0)
    m.Equation(0.84084*x[159] - 0.84084*x[65] + x[290] <= 0)
    m.Equation(0.84084*x[159] - 0.84084*x[65] + x[291] <= 0)
    m.Equation(0.84084*x[160] - 0.84084*x[65] - 0.84084*x[66] + 0.84084*x[161] + x[292] <= 0)
    m.Equation(0.84084*x[162] - 0.84084*x[67] + x[293] <= 0)
    m.Equation(x[524] <= 0)
    m.Equation(0.5586*x[163] - 0.5586*x[68] + x[525] <= 0)
    m.Equation(x[526] <= 0)
    m.Equation(0.6468*x[163] - 0.6468*x[68] + x[527] <= 0)
    m.Equation(x[528] <= 0)
    m.Equation(0.735*x[163] - 0.735*x[68] + x[529] <= 0)
    m.Equation(0.3332*x[164] - 0.3332*x[68] - 0.3332*x[69] + 0.3332*x[165] + x[530] <= 0)
    m.Equation(x[531] <= 0)
    m.Equation(0.5586*x[166] - 0.5586*x[70] + x[532] <= 0)
    m.Equation(x[533] <= 0)
    m.Equation(0.6174*x[166] - 0.6174*x[70] + x[534] <= 0)
    m.Equation(x[535] <= 0)
    m.Equation(0.7742*x[166] - 0.7742*x[70] + x[536] <= 0)
    m.Equation(0.3332*x[167] - 0.3332*x[70] - 0.3332*x[71] + 0.3332*x[168] + x[537] <= 0)
    m.Equation(x[538] <= 0)
    m.Equation(0.5978*x[169] - 0.5978*x[72] + x[539] <= 0)
    m.Equation(x[540] <= 0)
    m.Equation(0.6859999999999999*x[169] - 0.6859999999999999*x[72] + x[541] <= 0)
    m.Equation(x[542] <= 0)
    m.Equation(0.735*x[169] - 0.735*x[72] + x[543] <= 0)
    m.Equation(0.3626*x[170] - 0.3626*x[72] - 0.3626*x[74] + 0.3626*x[173] + x[544] <= 0)
    m.Equation(x[545] <= 0)
    m.Equation(0.6272*x[171] - 0.6272*x[73] + x[546] <= 0)
    m.Equation(x[547] <= 0)
    m.Equation(0.6174*x[171] - 0.6174*x[73] + x[548] <= 0)
    m.Equation(x[549] <= 0)
    m.Equation(0.7252*x[171] - 0.7252*x[73] + x[550] <= 0)
    m.Equation(0.392*x[172] - 0.392*x[73] - 0.392*x[75] + 0.392*x[174] + x[551] <= 0)
    m.Equation(x[294] - 7.95*x[192] == 0)
    m.Equation(x[295] - 7.95*x[193] == 0)
    m.Equation(x[296] - 7.95*x[194] == 0)
    m.Equation(x[297] - 7.95*x[195] == 0)
    m.Equation(x[298] - 7.95*x[196] == 0)
    m.Equation(x[299] - 7.95*x[197] == 0)
    m.Equation(x[300] - 7.95*x[198] == 0)
    m.Equation(x[301] - 10.38*x[199] == 0)
    m.Equation(x[302] - 9*x[200] == 0)
    m.Equation(x[303] - 9*x[201] == 0)
    m.Equation(x[304] - 9*x[202] == 0)
    m.Equation(x[305] - 9*x[203] == 0)
    m.Equation(x[306] - 9*x[204] == 0)
    m.Equation(x[307] - 9*x[205] == 0)
    m.Equation(x[308] - 9*x[206] == 0)
    m.Equation(x[309] - 6.705*x[207] == 0)
    m.Equation(x[310] - 6.705*x[208] == 0)
    m.Equation(x[311] - 6.705*x[209] == 0)
    m.Equation(x[312] - 6.705*x[210] == 0)
    m.Equation(x[313] - 6.705*x[211] == 0)
    m.Equation(x[314] - 6.705*x[212] == 0)
    m.Equation(x[315] - 6.705*x[213] == 0)
    m.Equation(x[316] - 10.08*x[214] == 0)
    m.Equation(x[317] - 10.39*x[215] == 0)
    m.Equation(x[318] - 10.39*x[216] == 0)
    m.Equation(x[319] - 10.39*x[217] == 0)
    m.Equation(x[320] - 10.39*x[218] == 0)
    m.Equation(x[321] - 10.39*x[219] == 0)
    m.Equation(x[322] - 10.39*x[220] == 0)
    m.Equation(x[323] - 10.39*x[221] == 0)
    m.Equation(x[324] - 9.72*x[426] == 0)
    m.Equation(x[325] - 12.5*x[222] == 0)
    m.Equation(x[326] - 12.5*x[223] == 0)
    m.Equation(x[327] - 12.5*x[224] == 0)
    m.Equation(x[328] - 12.5*x[225] == 0)
    m.Equation(x[329] - 12.5*x[226] == 0)
    m.Equation(x[330] - 12.5*x[227] == 0)
    m.Equation(x[331] - 12.5*x[228] == 0)
    m.Equation(x[332] - 16.3208*x[229] == 0)
    m.Equation(x[333] - 7.95*x[230] == 0)
    m.Equation(x[334] - 7.95*x[231] == 0)
    m.Equation(x[335] - 7.95*x[232] == 0)
    m.Equation(x[336] - 7.95*x[233] == 0)
    m.Equation(x[337] - 7.95*x[234] == 0)
    m.Equation(x[338] - 7.95*x[235] == 0)
    m.Equation(x[339] - 7.95*x[236] == 0)
    m.Equation(x[340] - 9.5*x[237] == 0)
    m.Equation(x[341] - 9.5*x[238] == 0)
    m.Equation(x[342] - 9.5*x[239] == 0)
    m.Equation(x[343] - 9.5*x[240] == 0)
    m.Equation(x[344] - 9.5*x[241] == 0)
    m.Equation(x[345] - 9.5*x[242] == 0)
    m.Equation(x[346] - 6.705*x[243] == 0)
    m.Equation(x[347] - 6.705*x[244] == 0)
    m.Equation(x[348] - 6.705*x[245] == 0)
    m.Equation(x[349] - 6.705*x[246] == 0)
    m.Equation(x[350] - 6.705*x[247] == 0)
    m.Equation(x[351] - 6.705*x[248] == 0)
    m.Equation(x[352] - 6.705*x[249] == 0)
    m.Equation(x[353] - 10.39*x[250] == 0)
    m.Equation(x[354] - 10.39*x[251] == 0)
    m.Equation(x[355] - 10.39*x[252] == 0)
    m.Equation(x[356] - 10.39*x[253] == 0)
    m.Equation(x[357] - 10.39*x[254] == 0)
    m.Equation(x[358] - 10.39*x[255] == 0)
    m.Equation(x[359] - 10.39*x[256] == 0)
    m.Equation(x[360] - 9.72*x[431] == 0)
    m.Equation(x[361] - 12.5*x[257] == 0)
    m.Equation(x[362] - 12.5*x[258] == 0)
    m.Equation(x[363] - 12.5*x[259] == 0)
    m.Equation(x[364] - 12.5*x[260] == 0)
    m.Equation(x[365] - 12.5*x[261] == 0)
    m.Equation(x[366] - 12.5*x[262] == 0)
    m.Equation(x[367] - 12.5*x[263] == 0)
    m.Equation(x[368] - 6.705*x[271] == 0)
    m.Equation(x[369] - 6.705*x[272] == 0)
    m.Equation(x[370] - 6.705*x[273] == 0)
    m.Equation(x[371] - 6.705*x[274] == 0)
    m.Equation(x[372] - 6.705*x[275] == 0)
    m.Equation(x[373] - 6.705*x[276] == 0)
    m.Equation(x[374] - 6.705*x[277] == 0)
    m.Equation(x[375] - 10.08*x[278] == 0)
    m.Equation(x[376] - 10.39*x[279] == 0)
    m.Equation(x[377] - 10.39*x[280] == 0)
    m.Equation(x[378] - 10.39*x[281] == 0)
    m.Equation(x[379] - 10.39*x[282] == 0)
    m.Equation(x[380] - 10.39*x[283] == 0)
    m.Equation(x[381] - 10.39*x[284] == 0)
    m.Equation(x[382] - 10.39*x[285] == 0)
    m.Equation(x[383] - 12.5*x[286] == 0)
    m.Equation(x[384] - 12.5*x[287] == 0)
    m.Equation(x[385] - 12.5*x[288] == 0)
    m.Equation(x[386] - 12.5*x[289] == 0)
    m.Equation(x[387] - 12.5*x[290] == 0)
    m.Equation(x[388] - 12.5*x[291] == 0)
    m.Equation(x[389] - 12.5*x[292] == 0)
    m.Equation(x[390] - 16.3208*x[293] == 0)
    m.Equation(x[552] - x[181] <= 3)
    m.Equation(x[553] - x[181] <= 3)
    m.Equation(x[554] - x[181] <= 3)
    m.Equation(x[555] - x[181] <= 3)
    m.Equation(x[556] - x[181] <= 3)
    m.Equation(x[557] - x[181] <= 3)
    m.Equation(x[558] - x[181] - x[182] <= 3)
    m.Equation(x[559] - x[181] <= 3)
    m.Equation(x[560] - x[181] <= 3)
    m.Equation(x[561] - x[181] <= 3)
    m.Equation(x[562] - x[181] <= 3)
    m.Equation(x[563] - x[181] <= 3)
    m.Equation(x[564] - x[181] <= 3)
    m.Equation(x[565] - x[181] - x[182] <= 3)
    m.Equation(x[566] - x[183] <= 6)
    m.Equation(x[567] - x[183] <= 6)
    m.Equation(x[568] - x[183] <= 6)
    m.Equation(x[569] - x[183] <= 6)
    m.Equation(x[570] - x[183] <= 6)
    m.Equation(x[571] - x[183] <= 6)
    m.Equation(x[572] - x[183] - x[184] <= 6)
    m.Equation(x[573] - x[183] <= 6)
    m.Equation(x[574] - x[183] <= 6)
    m.Equation(x[575] - x[183] <= 6)
    m.Equation(x[576] - x[183] <= 6)
    m.Equation(x[577] - x[183] <= 6)
    m.Equation(x[578] - x[183] <= 6)
    m.Equation(x[579] - x[183] - x[184] <= 6)
    m.Equation(x[185] + x[192] + x[200] + x[207] + x[215] + x[222] - x[403] + x[440] + x[447] + x[454] + x[461]
        + x[468] + x[475] - x[552] + 0.96*x[559] == 0)
    m.Equation(x[186] + x[193] + x[201] + x[208] + x[216] + x[223] - x[404] + x[441] + x[448] + x[455] + x[462]
        + x[469] + x[476] - x[553] + 0.96*x[560] == 0)
    m.Equation(x[187] + x[194] + x[202] + x[209] + x[217] + x[224] - x[405] + x[442] + x[449] + x[456] + x[463]
        + x[470] + x[477] - x[554] + 0.96*x[561] == 0)
    m.Equation(x[188] + x[195] + x[203] + x[210] + x[218] + x[225] - x[406] + x[443] + x[450] + x[457] + x[464]
        + x[471] + x[478] - x[555] + 0.96*x[562] == 0)
    m.Equation(x[189] + x[196] + x[204] + x[211] + x[219] + x[226] - x[407] + x[444] + x[451] + x[458] + x[465]
        + x[472] + x[479] - x[556] + 0.96*x[563] == 0)
    m.Equation(x[190] + x[197] + x[205] + x[212] + x[220] + x[227] - x[408] + x[445] + x[452] + x[459] + x[466]
        + x[473] + x[480] - x[557] + 0.96*x[564] == 0)
    m.Equation(x[191] + x[198] + x[199] + x[206] + x[213] + x[214] + x[221] + x[228] + x[229] - x[409] + x[426]
        + x[446] + x[453] + x[460] + x[467] + x[474] + x[481] - x[558] + 0.96*x[565] == 0)
    m.Equation(x[230] + x[237] + x[243] + x[250] + x[257] - x[410] + x[482] + x[489] + x[496] + x[503] + x[510]
        + x[517] + 0.96*x[552] - x[559] - x[566] + 0.94*x[573] == 0)
    m.Equation(x[231] + x[238] + x[244] + x[251] + x[258] - x[411] + x[483] + x[490] + x[497] + x[504] + x[511]
        + x[518] + 0.96*x[553] - x[560] - x[567] + 0.94*x[574] == 0)
    m.Equation(x[232] + x[239] + x[245] + x[252] + x[259] - x[412] + x[484] + x[491] + x[498] + x[505] + x[512]
        + x[519] + 0.96*x[554] - x[561] - x[568] + 0.94*x[575] == 0)
    m.Equation(x[233] + x[240] + x[246] + x[253] + x[260] - x[413] + x[485] + x[492] + x[499] + x[506] + x[513]
        + x[520] + 0.96*x[555] - x[562] - x[569] + 0.94*x[576] == 0)
    m.Equation(x[234] + x[241] + x[247] + x[254] + x[261] - x[414] + x[486] + x[493] + x[500] + x[507] + x[514]
        + x[521] + 0.96*x[556] - x[563] - x[570] + 0.94*x[577] == 0)
    m.Equation(x[235] + x[242] + x[248] + x[255] + x[262] - x[415] + x[487] + x[494] + x[501] + x[508] + x[515]
        + x[522] + 0.96*x[557] - x[564] - x[571] + 0.94*x[578] == 0)
    m.Equation(x[236] + x[249] + x[256] + x[263] - x[416] + x[431] + x[488] + x[495] + x[502] + x[509] + x[516]
        + x[523] + 0.96*x[558] - x[565] - x[572] + 0.94*x[579] == 0)
    m.Equation(x[264] + x[271] + x[279] + x[286] - x[417] + x[524] + x[531] + x[538] + x[545] + 0.94*x[566] - x[573] == 0)
    m.Equation(x[265] + x[272] + x[280] + x[287] - x[418] + x[525] + x[532] + x[539] + x[546] + 0.94*x[567] - x[574] == 0)
    m.Equation(x[266] + x[273] + x[281] + x[288] - x[419] + x[526] + x[533] + x[540] + x[547] + 0.94*x[568] - x[575] == 0)
    m.Equation(x[267] + x[274] + x[282] + x[289] - x[420] + x[527] + x[534] + x[541] + x[548] + 0.94*x[569] - x[576] == 0)
    m.Equation(x[268] + x[275] + x[283] + x[290] - x[421] + x[528] + x[535] + x[542] + x[549] + 0.94*x[570] - x[577] == 0)
    m.Equation(x[269] + x[276] + x[284] + x[291] - x[422] + x[529] + x[536] + x[543] + x[550] + 0.94*x[571] - x[578] == 0)
    m.Equation(x[270] + x[277] + x[278] + x[285] + x[292] + x[293] - x[423] + x[530] + x[537] + x[544] + x[551]
        + 0.94*x[572] - x[579] == 0)
    m.Equation(0.947*x[403] == 5)
    m.Equation(0.947*x[404] == 4)
    m.Equation(0.947*x[405] == 4.5)
    m.Equation(0.947*x[406] == 4.2)
    m.Equation(0.947*x[407] == 4)
    m.Equation(0.947*x[408] == 6)
    m.Equation(0.947*x[409] == 6)
    m.Equation(0.947*x[410] == 3.7)
    m.Equation(0.947*x[411] == 3)
    m.Equation(0.947*x[412] == 3.6)
    m.Equation(0.947*x[413] == 3.3)
    m.Equation(0.947*x[414] == 3)
    m.Equation(0.947*x[415] == 4)
    m.Equation(0.947*x[416] == 4.6)
    m.Equation(0.947*x[417] == 6)
    m.Equation(0.947*x[418] == 7)
    m.Equation(0.947*x[419] == 6.5)
    m.Equation(0.947*x[420] == 7.2)
    m.Equation(0.947*x[421] == 8)
    m.Equation(0.947*x[422] == 10)
    m.Equation(0.947*x[423] == 10.5)
    t0 = m.Intermediate(22426632.453973144*x[0] + 2569420.47651512*x[1] + 5180634.4286800325*x[2] + 1348272.6624421058*x[3]
        + 762698.4503151672*x[4] + 1592043.73027985*x[5] + 835405.9051712567*x[6]
        + 472577.10328723403*x[7] + 5154346.2174219815*x[8] + 835405.9051712567*x[9]
        + 472577.10328723403*x[10] + 5180634.4286800325*x[11] + 1970651.2295742224*x[12]
        + 3537714.6541861547*x[13] + 1345704.2432023094*x[14] + 2175743.2691970286*x[15]
        + 1348272.6624421058*x[16] + 512866.75727084914*x[17] + 1512399.591787776*x[18]
        + 762698.4503151672*x[19] + 290121.3470279332*x[20] + 2356069.450830341*x[21]
        + 4067519.3325488907*x[22] + 1547235.5913842567*x[23] + 2377274.617378976*x[24]
        + 4194145.061907285*x[25] + 1405777.921968848*x[26] + 3787305.918035196*x[27]
        + 1281217.624666748*x[28] + 3018410.87851184*x[29] + 3072174.890105259*x[30]
        + 1056681.149737305*x[31] + 1077132.335207346*x[32] + 2373324.261594761*x[33]
        + 2381210.060003615*x[34] + 902784.09694345*x[35] + 905783.7601207149*x[36]
        + 2839933.5532147703*x[37] + 1080276.6776148896*x[38] + 1090902.6021591015*x[39]
        + 414966.27177345415*x[40] + 622443.2324575506*x[41] + 236769.9435791215*x[42]
        + 1888568.8437173143*x[43] + 3263777.2959049586*x[44] + 1241501.7561604474*x[45]
        + 3355316.049525828*x[46] + 1124622.3375750785*x[47] + 3029844.734428157*x[48]
        + 1024974.0997333985*x[49] + 2501697.3184551545*x[50] + 2419188.248798792*x[51]
        + 878426.7385739964*x[52] + 847041.2776217236*x[53] + 1912559.8938708492*x[54]
        + 1917433.9312447957*x[55] + 727514.8552512765*x[56] + 729368.8806368132*x[57]
        + 6160762.47178698*x[58] + 2343480.1870849347*x[59] + 1605642.7227251101*x[60]
        + 610767.242768244*x[61] + 1810206.6441885561*x[62] + 902953.6681727839*x[63]
        + 343472.750476745*x[64] + 4871261.369192822*x[65] + 1852969.4266080658*x[66]
        + 2849016.2578017293*x[67] + 5032974.074288743*x[68] + 1686933.5063626177*x[69]
        + 4544767.101642234*x[70] + 1537461.149600098*x[71] + 3636343.0940410728*x[72]
        + 3626194.4153081747*x[73] + 1273437.924000889*x[74] + 1269577.4882764881*x[75]
        - 149812.16338799387*x[76] - 91971.67264550312*x[77] - 41100.64134688006*x[78]
        - 25232.228451874984*x[79])
    t1 = m.Intermediate(-(34261.39040960208*x[80]) - 21033.521657188972*x[81] - 149812.16338799387*x[82]
        - 41100.64134688006*x[83] - 34261.39040960208*x[84] - 41100.64134688006*x[85]
        - 34261.39040960208*x[86] - 202572.09918985257*x[87] - 124361.69649022377*x[88]
        - 124361.69649022377*x[89] - 177545.3158895799*x[90] - 41100.64134688006*x[91]
        - 25232.228451874984*x[92] - 25232.228451874984*x[93] - 73577.33811640249*x[94]
        - 34261.39040960208*x[95] - 21033.521657188972*x[96] - 21033.521657188972*x[97]
        - 507843.5837382128*x[98] - 618789.3705156269*x[99] - 379882.9957096868*x[100]
        - 379882.9957096868*x[101] - 433066.6151090429*x[102] - 293110.7544547706*x[103]
        - 179944.57691511477*x[104] - 163949.50341154903*x[105] - 293110.7544547706*x[106]
        - 179944.57691511477*x[107] - 163949.50341154903*x[108] - 293110.7544547706*x[109]
        - 179944.57691511477*x[110] - 293110.7544547706*x[111] - 179944.57691511477*x[112]
        - 163949.50341154903*x[113] - 163949.50341154903*x[114] - 390814.3392730275*x[115]
        - 239926.1025534864*x[116] - 390814.3392730275*x[117] - 239926.1025534864*x[118]
        - 239926.1025534864*x[119] - 239926.1025534864*x[120] - 162057.67935188208*x[121]
        - 99489.35719217903*x[122] - 99489.35719217903*x[123] - 32880.513077504045*x[124]
        - 20185.782761499988*x[125] - 20185.782761499988*x[126] - 27409.11232768166*x[127]
        - 16826.817325751177*x[128] - 16826.817325751177*x[129] - 406274.86699057027*x[130]
        - 495031.4964125015*x[131] - 303906.3965677494*x[132] - 303906.3965677494*x[133]
        - 234488.6035638165*x[134] - 143955.66153209182*x[135] - 131159.6027292392*x[136]
        - 234488.6035638165*x[137] - 143955.66153209182*x[138] - 131159.6027292392*x[139]
        - 234488.6035638165*x[140] - 143955.66153209182*x[141] - 234488.6035638165*x[142]
        - 143955.66153209182*x[143] - 131159.6027292392*x[144] - 131159.6027292392*x[145]
        - 312651.471418422*x[146] - 191940.8820427891*x[147] - 312651.471418422*x[148]
        - 191940.8820427891*x[149] - 191940.8820427891*x[150] - 191940.8820427891*x[151]
        - 49320.76961625607*x[152] - 30278.67414224998*x[153] - 30278.67414224998*x[154]
        - 88292.805739683*x[155] - 41113.66849152249*x[156] - 25240.225988626768*x[157]
        - 25240.225988626768*x[158] - 742547.2446187522*x[159])
    t2 = m.Intermediate(750631.991938215*x[175] - 455859.5948516241*x[160] - 455859.5948516241*x[161]
        - 519679.9381308515*x[162] - 351732.9053457247*x[163] - 215933.49229813775*x[164]
        - 196739.40409385882*x[165] - 351732.9053457247*x[166] - 215933.49229813775*x[167]
        - 196739.40409385882*x[168] - 351732.9053457247*x[169] - 215933.49229813775*x[170]
        - 351732.9053457247*x[171] - 215933.49229813775*x[172] - 196739.40409385882*x[173]
        - 196739.40409385882*x[174] + 285531.410917887*x[176] + 697017.9240237465*x[177]
        + 265137.26222574647*x[178] + 1447311.9385567533*x[179] + 550540.110590473*x[180]
        + 140608.68986271293*x[181] + 53485.85996201537*x[182] + 281217.37972542585*x[183]
        + 106971.71992403074*x[184] + 221253.44147573184*x[185] + 221253.44147573184*x[186]
        + 221253.44147573184*x[187] + 221253.44147573184*x[188] + 442509.30600036716*x[189]
        + 442509.30600036716*x[190] + 1086649.3110749952*x[191] + 46677.338943589886*x[192]
        + 46677.338943589886*x[193] + 46677.338943589886*x[194] + 46677.338943589886*x[195]
        + 93355.18907233553*x[196] + 93355.18907233553*x[197] + 229247.95143324093*x[198]
        + 371563.95798048214*x[199] + 26093.01772519904*x[200] + 26093.01772519904*x[201]
        + 26093.01772519904*x[202] + 26093.01772519904*x[203] + 52186.32120711926*x[204]
        + 52186.32120711926*x[205] + 128151.4969703428*x[206] + 26193.552587610837*x[207]
        + 26193.552587610837*x[208] + 26193.552587610837*x[209] + 26193.552587610837*x[210]
        + 52387.39203294669*x[211] + 52387.39203294669*x[212] + 128645.2571498462*x[213]
        + 350532.0358306436*x[214] + 213402.51290723815*x[215] + 213402.51290723815*x[216]
        + 213402.51290723815*x[217] + 213402.51290723815*x[218] + 426807.3628842251*x[219]
        + 426807.3628842251*x[220] + 1048090.7871336243*x[221] + 107058.11684309605*x[222]
        + 107058.11684309605*x[223] + 107058.11684309605*x[224] + 107058.11684309605*x[225]
        + 214117.40612920994*x[226] + 214117.40612920994*x[227] + 525798.0537459654*x[228]
        + 758758.6294296706*x[229] + 46677.338943589886*x[230] + 46677.338943589886*x[231]
        + 46677.338943589886*x[232] + 46677.338943589886*x[233] + 93355.18907233553*x[234]
        + 93355.18907233553*x[235] + 229247.95143324093*x[236] + 27627.901120798986*x[237]
        + 27627.901120798986*x[238] + 27627.901120798986*x[239])
    t3 = m.Intermediate(27627.901120798986*x[240] + 55256.10480753805*x[241] + 55256.10480753805*x[242]
        + 26193.552587610837*x[243] + 26193.552587610837*x[244] + 26193.552587610837*x[245]
        + 26193.552587610837*x[246] + 52387.39203294669*x[247] + 52387.39203294669*x[248]
        + 128645.2571498462*x[249] + 213402.51290723815*x[250] + 213402.51290723815*x[251]
        + 213402.51290723815*x[252] + 213402.51290723815*x[253] + 426807.3628842251*x[254]
        + 426807.3628842251*x[255] + 1048090.7871336243*x[256] + 107058.11684309605*x[257]
        + 107058.11684309605*x[258] + 107058.11684309605*x[259] + 107058.11684309605*x[260]
        + 214117.40612920994*x[261] + 214117.40612920994*x[262] + 525798.0537459654*x[263]
        + 221253.44147573184*x[264] + 221253.44147573184*x[265] + 221253.44147573184*x[266]
        + 221253.44147573184*x[267] + 442509.30600036716*x[268] + 442509.30600036716*x[269]
        + 1086649.3110749952*x[270] + 26193.552587610837*x[271] + 26193.552587610837*x[272]
        + 26193.552587610837*x[273] + 26193.552587610837*x[274] + 52387.39203294669*x[275]
        + 52387.39203294669*x[276] + 128645.2571498462*x[277] + 350532.0358306436*x[278]
        + 213402.51290723815*x[279] + 213402.51290723815*x[280] + 213402.51290723815*x[281]
        + 213402.51290723815*x[282] + 426807.3628842251*x[283] + 426807.3628842251*x[284]
        + 1048090.7871336243*x[285] + 107058.11684309605*x[286] + 107058.11684309605*x[287]
        + 107058.11684309605*x[288] + 107058.11684309605*x[289] + 214117.40612920994*x[290]
        + 214117.40612920994*x[291] + 525798.0537459654*x[292] + 758758.6294296706*x[293]
        + 13813.950560399493*x[294] + 13813.950560399493*x[295] + 13813.950560399493*x[296]
        + 13813.950560399493*x[297] + 27628.052403769027*x[298] + 27628.052403769027*x[299]
        + 75383.23351196636*x[300] + 75383.23351196636*x[301] + 13813.950560399493*x[302]
        + 13813.950560399493*x[303] + 13813.950560399493*x[304] + 13813.950560399493*x[305]
        + 27628.052403769027*x[306] + 27628.052403769027*x[307] + 75383.23351196636*x[308]
        + 38372.084889998594*x[309] + 38372.084889998594*x[310] + 38372.084889998594*x[311]
        + 38372.084889998594*x[312] + 76744.5900104695*x[313] + 76744.5900104695*x[314]
        + 226149.7005358991*x[315] + 226149.7005358991*x[316] + 38372.084889998594*x[317]
        + 38372.084889998594*x[318] + 38372.084889998594*x[319])
    t4 = m.Intermediate(38372.084889998594*x[320] + 76744.5900104695*x[321] + 76744.5900104695*x[322]
        + 226149.7005358991*x[323] + 82921.556863163*x[324] + 23023.250933999156*x[325]
        + 23023.250933999156*x[326] + 23023.250933999156*x[327] + 23023.250933999156*x[328]
        + 46046.754006281706*x[329] + 46046.754006281706*x[330] + 282687.12566987384*x[331]
        + 282687.12566987384*x[332] + 13813.950560399493*x[333] + 13813.950560399493*x[334]
        + 13813.950560399493*x[335] + 13813.950560399493*x[336] + 27628.052403769027*x[337]
        + 27628.052403769027*x[338] + 75383.23351196636*x[339] + 13813.950560399493*x[340]
        + 13813.950560399493*x[341] + 13813.950560399493*x[342] + 13813.950560399493*x[343]
        + 27628.052403769027*x[344] + 27628.052403769027*x[345] + 38372.084889998594*x[346]
        + 38372.084889998594*x[347] + 38372.084889998594*x[348] + 38372.084889998594*x[349]
        + 76744.5900104695*x[350] + 76744.5900104695*x[351] + 226149.7005358991*x[352]
        + 38372.084889998594*x[353] + 38372.084889998594*x[354] + 38372.084889998594*x[355]
        + 38372.084889998594*x[356] + 76744.5900104695*x[357] + 76744.5900104695*x[358]
        + 226149.7005358991*x[359] + 82921.556863163*x[360] + 23023.250933999156*x[361]
        + 23023.250933999156*x[362] + 23023.250933999156*x[363] + 23023.250933999156*x[364]
        + 46046.754006281706*x[365] + 46046.754006281706*x[366] + 282687.12566987384*x[367]
        + 38372.084889998594*x[368] + 38372.084889998594*x[369] + 38372.084889998594*x[370]
        + 38372.084889998594*x[371] + 76744.5900104695*x[372] + 76744.5900104695*x[373]
        + 226149.7005358991*x[374] + 226149.7005358991*x[375] + 38372.084889998594*x[376]
        + 38372.084889998594*x[377] + 38372.084889998594*x[378] + 38372.084889998594*x[379]
        + 76744.5900104695*x[380] + 76744.5900104695*x[381] + 226149.7005358991*x[382]
        + 23023.250933999156*x[383] + 23023.250933999156*x[384] + 23023.250933999156*x[385]
        + 23023.250933999156*x[386] + 46046.754006281706*x[387] + 46046.754006281706*x[388]
        + 282687.12566987384*x[389] + 282687.12566987384*x[390])
    m.Minimize(t0 + t1 + t2 + t3 + t4)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
