"""heatexch_gen3

Set:          X2, MINLPLib
Application:  Heat Exchanger Network
Type:         MINLP, minimize
Solver size:  780 variables (60 integer), 510 equations, 200 slacks
Model:        580 variables, 510 constraints (310 equalities), 1,280 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; nonlinear constraints; functions: log division
              powers
Reference:    64843.69761, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       heatexch_gen3.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(160, lb=93.3, ub=160) for _ in range(2)]
    x += [m.Var(248.9, lb=137.8, ub=248.9) for _ in range(2)]
    x += [m.Var(226.7, lb=65.6, ub=226.7) for _ in range(2)]
    x += [m.Var(271.1, lb=148.9, ub=271.1) for _ in range(2)]
    x += [m.Var(198.9, lb=65.6, ub=198.9) for _ in range(2)]
    x += [m.Var(60, lb=60, ub=160) for _ in range(2)]
    x += [m.Var(115.6, lb=115.6, ub=221.7) for _ in range(2)]
    x += [m.Var(37.8, lb=37.8, ub=221.1) for _ in range(2)]
    x += [m.Var(82.2, lb=82.2, ub=176.7) for _ in range(2)]
    x += [m.Var(93.3, lb=93.3, ub=204.4) for _ in range(2)]
    x += [m.Var(586.96, lb=0) for _ in range(10)]
    x += [m.Var(760, lb=0) for _ in range(2)]
    x += [m.Var(647.21, lb=0) for _ in range(2)]
    x += [m.Var(1177.66, lb=0) for _ in range(6)]
    x += [m.Var(760, lb=0) for _ in range(2)]
    x += [m.Var(647.21, lb=0) for _ in range(2)]
    x += [m.Var(1539.72, lb=0) for _ in range(2)]
    x += [m.Var(1634.85, lb=0) for _ in range(2)]
    x += [m.Var(1544.29, lb=0) for _ in range(2)]
    x += [m.Var(760, lb=0) for _ in range(2)]
    x += [m.Var(647.21, lb=0) for _ in range(2)]
    x += [m.Var(1539.72, lb=0) for _ in range(6)]
    x += [m.Var(760, lb=0) for _ in range(2)]
    x += [m.Var(647.21, lb=0) for _ in range(2)]
    x += [m.Var(1539.72, lb=0) for _ in range(2)]
    x += [m.Var(1634.85, lb=0) for _ in range(2)]
    x += [m.Var(1544.29, lb=0) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(10)]
    x += [m.Var(100, lb=10) for _ in range(3)]
    x += [m.Var(44.4, lb=10) for _ in range(3)]
    x += [m.Var(122.2, lb=10) for _ in range(3)]
    x += [m.Var(77.8, lb=10) for _ in range(3)]
    x += [m.Var(66.7, lb=10) for _ in range(3)]
    x += [m.Var(188.9, lb=10) for _ in range(3)]
    x += [m.Var(133.3, lb=10) for _ in range(3)]
    x += [m.Var(211.1, lb=10) for _ in range(3)]
    x += [m.Var(166.7, lb=10) for _ in range(3)]
    x += [m.Var(155.6, lb=10) for _ in range(3)]
    x += [m.Var(166.7, lb=10) for _ in range(3)]
    x += [m.Var(111.1, lb=10) for _ in range(3)]
    x += [m.Var(188.9, lb=10) for _ in range(3)]
    x += [m.Var(144.5, lb=10) for _ in range(3)]
    x += [m.Var(133.4, lb=10) for _ in range(3)]
    x += [m.Var(211.1, lb=10) for _ in range(3)]
    x += [m.Var(155.5, lb=10) for _ in range(3)]
    x += [m.Var(233.3, lb=10) for _ in range(3)]
    x += [m.Var(188.9, lb=10) for _ in range(3)]
    x += [m.Var(177.8, lb=10) for _ in range(3)]
    x += [m.Var(138.9, lb=10) for _ in range(3)]
    x += [m.Var(83.3, lb=10) for _ in range(3)]
    x += [m.Var(161.1, lb=10) for _ in range(3)]
    x += [m.Var(116.7, lb=10) for _ in range(3)]
    x += [m.Var(105.6, lb=10) for _ in range(3)]
    x.append(m.Var(120, lb=10))
    x.append(m.Var(208.9, lb=10))
    x.append(m.Var(186.7, lb=10))
    x.append(m.Var(231.1, lb=10))
    x.append(m.Var(158.9, lb=10))
    x.append(m.Var(180, lb=10))
    x.append(m.Var(124.4, lb=10))
    x.append(m.Var(202.2, lb=10))
    x.append(m.Var(157.8, lb=10))
    x.append(m.Var(146.7, lb=10))
    x += [m.Var(8.8, lb=0, ub=8.8) for _ in range(10)]
    x += [m.Var(10.6, lb=0, ub=10.6) for _ in range(10)]
    x += [m.Var(14.8, lb=0, ub=14.8) for _ in range(10)]
    x += [m.Var(12.6, lb=0, ub=12.6) for _ in range(10)]
    x += [m.Var(17.7, lb=0, ub=17.7) for _ in range(10)]
    x += [m.Var(7.6, lb=0, ub=7.6) for _ in range(2)]
    x += [m.Var(6.1, lb=0, ub=6.1) for _ in range(2)]
    x += [m.Var(8.4, lb=0, ub=8.4) for _ in range(2)]
    x += [m.Var(17.3, lb=0, ub=17.3) for _ in range(2)]
    x += [m.Var(13.9, lb=0, ub=13.9) for _ in range(2)]
    x += [m.Var(7.6, lb=0, ub=7.6) for _ in range(2)]
    x += [m.Var(6.1, lb=0, ub=6.1) for _ in range(2)]
    x += [m.Var(8.4, lb=0, ub=8.4) for _ in range(2)]
    x += [m.Var(17.3, lb=0, ub=17.3) for _ in range(2)]
    x += [m.Var(13.9, lb=0, ub=13.9) for _ in range(2)]
    x += [m.Var(7.6, lb=0, ub=7.6) for _ in range(2)]
    x += [m.Var(6.1, lb=0, ub=6.1) for _ in range(2)]
    x += [m.Var(8.4, lb=0, ub=8.4) for _ in range(2)]
    x += [m.Var(17.3, lb=0, ub=17.3) for _ in range(2)]
    x += [m.Var(13.9, lb=0, ub=13.9) for _ in range(2)]
    x += [m.Var(7.6, lb=0, ub=7.6) for _ in range(2)]
    x += [m.Var(6.1, lb=0, ub=6.1) for _ in range(2)]
    x += [m.Var(8.4, lb=0, ub=8.4) for _ in range(2)]
    x += [m.Var(17.3, lb=0, ub=17.3) for _ in range(2)]
    x += [m.Var(13.9, lb=0, ub=13.9) for _ in range(2)]
    x += [m.Var(7.6, lb=0, ub=7.6) for _ in range(2)]
    x += [m.Var(6.1, lb=0, ub=6.1) for _ in range(2)]
    x += [m.Var(8.4, lb=0, ub=8.4) for _ in range(2)]
    x += [m.Var(17.3, lb=0, ub=17.3) for _ in range(2)]
    x += [m.Var(13.9, lb=0, ub=13.9) for _ in range(2)]
    x += [m.Var(160, lb=93.3, ub=160) for _ in range(10)]
    x += [m.Var(248.9, lb=137.8, ub=248.9) for _ in range(10)]
    x += [m.Var(226.7, lb=65.6, ub=226.7) for _ in range(10)]
    x += [m.Var(271.1, lb=148.9, ub=271.1) for _ in range(10)]
    x += [m.Var(198.9, lb=65.6, ub=198.9) for _ in range(10)]
    x += [m.Var(60, lb=60, ub=160) for _ in range(2)]
    x += [m.Var(115.6, lb=115.6, ub=221.7) for _ in range(2)]
    x += [m.Var(37.8, lb=37.8, ub=221.1) for _ in range(2)]
    x += [m.Var(82.2, lb=82.2, ub=176.7) for _ in range(2)]
    x += [m.Var(93.3, lb=93.3, ub=204.4) for _ in range(2)]
    x += [m.Var(60, lb=60, ub=160) for _ in range(2)]
    x += [m.Var(115.6, lb=115.6, ub=221.7) for _ in range(2)]
    x += [m.Var(37.8, lb=37.8, ub=221.1) for _ in range(2)]
    x += [m.Var(82.2, lb=82.2, ub=176.7) for _ in range(2)]
    x += [m.Var(93.3, lb=93.3, ub=204.4) for _ in range(2)]
    x += [m.Var(60, lb=60, ub=160) for _ in range(2)]
    x += [m.Var(115.6, lb=115.6, ub=221.7) for _ in range(2)]
    x += [m.Var(37.8, lb=37.8, ub=221.1) for _ in range(2)]
    x += [m.Var(82.2, lb=82.2, ub=176.7) for _ in range(2)]
    x += [m.Var(93.3, lb=93.3, ub=204.4) for _ in range(2)]
    x += [m.Var(60, lb=60, ub=160) for _ in range(2)]
    x += [m.Var(115.6, lb=115.6, ub=221.7) for _ in range(2)]
    x += [m.Var(37.8, lb=37.8, ub=221.1) for _ in range(2)]
    x += [m.Var(82.2, lb=82.2, ub=176.7) for _ in range(2)]
    x += [m.Var(93.3, lb=93.3, ub=204.4) for _ in range(2)]
    x += [m.Var(60, lb=60, ub=160) for _ in range(2)]
    x += [m.Var(115.6, lb=115.6, ub=221.7) for _ in range(2)]
    x += [m.Var(37.8, lb=37.8, ub=221.1) for _ in range(2)]
    x += [m.Var(82.2, lb=82.2, ub=176.7) for _ in range(2)]
    x += [m.Var(93.3, lb=93.3, ub=204.4) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(145)]
    x.append(m.Var(160, lb=93.3, ub=160))
    x.append(m.Var(248.9, lb=137.8, ub=248.9))
    x.append(m.Var(226.7, lb=65.6, ub=226.7))
    x.append(m.Var(271.1, lb=148.9, ub=271.1))
    x.append(m.Var(198.9, lb=65.6, ub=198.9))
    x.append(m.Var(60, lb=60, ub=160))
    x.append(m.Var(115.6, lb=115.6, ub=221.7))
    x.append(m.Var(37.8, lb=37.8, ub=221.1))
    x.append(m.Var(82.2, lb=82.2, ub=176.7))
    x.append(m.Var(93.3, lb=93.3, ub=204.4))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(60)]
    m.Equation(x[20] - x[165]*(x[0] - x[265]) == 0)
    m.Equation(x[21] - x[166]*(x[1] - x[266]) == 0)
    m.Equation(x[22] - x[167]*(x[0] - x[267]) == 0)
    m.Equation(x[23] - x[168]*(x[1] - x[268]) == 0)
    m.Equation(x[24] - x[169]*(x[0] - x[269]) == 0)
    m.Equation(x[25] - x[170]*(x[1] - x[270]) == 0)
    m.Equation(x[26] - x[171]*(x[0] - x[271]) == 0)
    m.Equation(x[27] - x[172]*(x[1] - x[272]) == 0)
    m.Equation(x[28] - x[173]*(x[0] - x[273]) == 0)
    m.Equation(x[29] - x[174]*(x[1] - x[274]) == 0)
    m.Equation(x[30] - x[175]*(x[2] - x[275]) == 0)
    m.Equation(x[31] - x[176]*(x[3] - x[276]) == 0)
    m.Equation(x[32] - x[177]*(x[2] - x[277]) == 0)
    m.Equation(x[33] - x[178]*(x[3] - x[278]) == 0)
    m.Equation(x[34] - x[179]*(x[2] - x[279]) == 0)
    m.Equation(x[35] - x[180]*(x[3] - x[280]) == 0)
    m.Equation(x[36] - x[181]*(x[2] - x[281]) == 0)
    m.Equation(x[37] - x[182]*(x[3] - x[282]) == 0)
    m.Equation(x[38] - x[183]*(x[2] - x[283]) == 0)
    m.Equation(x[39] - x[184]*(x[3] - x[284]) == 0)
    m.Equation(x[40] - x[185]*(x[4] - x[285]) == 0)
    m.Equation(x[41] - x[186]*(x[5] - x[286]) == 0)
    m.Equation(x[42] - x[187]*(x[4] - x[287]) == 0)
    m.Equation(x[43] - x[188]*(x[5] - x[288]) == 0)
    m.Equation(x[44] - x[189]*(x[4] - x[289]) == 0)
    m.Equation(x[45] - x[190]*(x[5] - x[290]) == 0)
    m.Equation(x[46] - x[191]*(x[4] - x[291]) == 0)
    m.Equation(x[47] - x[192]*(x[5] - x[292]) == 0)
    m.Equation(x[48] - x[193]*(x[4] - x[293]) == 0)
    m.Equation(x[49] - x[194]*(x[5] - x[294]) == 0)
    m.Equation(x[50] - x[195]*(x[6] - x[295]) == 0)
    m.Equation(x[51] - x[196]*(x[7] - x[296]) == 0)
    m.Equation(x[52] - x[197]*(x[6] - x[297]) == 0)
    m.Equation(x[53] - x[198]*(x[7] - x[298]) == 0)
    m.Equation(x[54] - x[199]*(x[6] - x[299]) == 0)
    m.Equation(x[55] - x[200]*(x[7] - x[300]) == 0)
    m.Equation(x[56] - x[201]*(x[6] - x[301]) == 0)
    m.Equation(x[57] - x[202]*(x[7] - x[302]) == 0)
    m.Equation(x[58] - x[203]*(x[6] - x[303]) == 0)
    m.Equation(x[59] - x[204]*(x[7] - x[304]) == 0)
    m.Equation(x[60] - x[205]*(x[8] - x[305]) == 0)
    m.Equation(x[61] - x[206]*(x[9] - x[306]) == 0)
    m.Equation(x[62] - x[207]*(x[8] - x[307]) == 0)
    m.Equation(x[63] - x[208]*(x[9] - x[308]) == 0)
    m.Equation(x[64] - x[209]*(x[8] - x[309]) == 0)
    m.Equation(x[65] - x[210]*(x[9] - x[310]) == 0)
    m.Equation(x[66] - x[211]*(x[8] - x[311]) == 0)
    m.Equation(x[67] - x[212]*(x[9] - x[312]) == 0)
    m.Equation(x[68] - x[213]*(x[8] - x[313]) == 0)
    m.Equation(x[69] - x[214]*(x[9] - x[314]) == 0)
    m.Equation(x[20] - x[215]*(x[315] - x[10]) == 0)
    m.Equation(x[21] - x[216]*(x[316] - x[11]) == 0)
    m.Equation(x[22] - x[217]*(x[317] - x[12]) == 0)
    m.Equation(x[23] - x[218]*(x[318] - x[13]) == 0)
    m.Equation(x[24] - x[219]*(x[319] - x[14]) == 0)
    m.Equation(x[25] - x[220]*(x[320] - x[15]) == 0)
    m.Equation(x[26] - x[221]*(x[321] - x[16]) == 0)
    m.Equation(x[27] - x[222]*(x[322] - x[17]) == 0)
    m.Equation(x[28] - x[223]*(x[323] - x[18]) == 0)
    m.Equation(x[29] - x[224]*(x[324] - x[19]) == 0)
    m.Equation(x[30] - x[225]*(x[325] - x[10]) == 0)
    m.Equation(x[31] - x[226]*(x[326] - x[11]) == 0)
    m.Equation(x[32] - x[227]*(x[327] - x[12]) == 0)
    m.Equation(x[33] - x[228]*(x[328] - x[13]) == 0)
    m.Equation(x[34] - x[229]*(x[329] - x[14]) == 0)
    m.Equation(x[35] - x[230]*(x[330] - x[15]) == 0)
    m.Equation(x[36] - x[231]*(x[331] - x[16]) == 0)
    m.Equation(x[37] - x[232]*(x[332] - x[17]) == 0)
    m.Equation(x[38] - x[233]*(x[333] - x[18]) == 0)
    m.Equation(x[39] - x[234]*(x[334] - x[19]) == 0)
    m.Equation(x[40] - x[235]*(x[335] - x[10]) == 0)
    m.Equation(x[41] - x[236]*(x[336] - x[11]) == 0)
    m.Equation(x[42] - x[237]*(x[337] - x[12]) == 0)
    m.Equation(x[43] - x[238]*(x[338] - x[13]) == 0)
    m.Equation(x[44] - x[239]*(x[339] - x[14]) == 0)
    m.Equation(x[45] - x[240]*(x[340] - x[15]) == 0)
    m.Equation(x[46] - x[241]*(x[341] - x[16]) == 0)
    m.Equation(x[47] - x[242]*(x[342] - x[17]) == 0)
    m.Equation(x[48] - x[243]*(x[343] - x[18]) == 0)
    m.Equation(x[49] - x[244]*(x[344] - x[19]) == 0)
    m.Equation(x[50] - x[245]*(x[345] - x[10]) == 0)
    m.Equation(x[51] - x[246]*(x[346] - x[11]) == 0)
    m.Equation(x[52] - x[247]*(x[347] - x[12]) == 0)
    m.Equation(x[53] - x[248]*(x[348] - x[13]) == 0)
    m.Equation(x[54] - x[249]*(x[349] - x[14]) == 0)
    m.Equation(x[55] - x[250]*(x[350] - x[15]) == 0)
    m.Equation(x[56] - x[251]*(x[351] - x[16]) == 0)
    m.Equation(x[57] - x[252]*(x[352] - x[17]) == 0)
    m.Equation(x[58] - x[253]*(x[353] - x[18]) == 0)
    m.Equation(x[59] - x[254]*(x[354] - x[19]) == 0)
    m.Equation(x[60] - x[255]*(x[355] - x[10]) == 0)
    m.Equation(x[61] - x[256]*(x[356] - x[11]) == 0)
    m.Equation(x[62] - x[257]*(x[357] - x[12]) == 0)
    m.Equation(x[63] - x[258]*(x[358] - x[13]) == 0)
    m.Equation(x[64] - x[259]*(x[359] - x[14]) == 0)
    m.Equation(x[65] - x[260]*(x[360] - x[15]) == 0)
    m.Equation(x[66] - x[261]*(x[361] - x[16]) == 0)
    m.Equation(x[67] - x[262]*(x[362] - x[17]) == 0)
    m.Equation(x[68] - x[263]*(x[363] - x[18]) == 0)
    m.Equation(x[69] - x[264]*(x[364] - x[19]) == 0)
    m.Equation(8.8*x[1] - x[165]*x[265] - x[167]*x[267] - x[169]*x[269] - x[171]*x[271] - x[173]*x[273] == 0)
    m.Equation(8.8*x[510] - x[166]*x[266] - x[168]*x[268] - x[170]*x[270] - x[172]*x[272] - x[174]*x[274] == 0)
    m.Equation(10.6*x[3] - x[175]*x[275] - x[177]*x[277] - x[179]*x[279] - x[181]*x[281] - x[183]*x[283] == 0)
    m.Equation(10.6*x[511] - x[176]*x[276] - x[178]*x[278] - x[180]*x[280] - x[182]*x[282] - x[184]*x[284] == 0)
    m.Equation(14.8*x[5] - x[185]*x[285] - x[187]*x[287] - x[189]*x[289] - x[191]*x[291] - x[193]*x[293] == 0)
    m.Equation(14.8*x[512] - x[186]*x[286] - x[188]*x[288] - x[190]*x[290] - x[192]*x[292] - x[194]*x[294] == 0)
    m.Equation(12.6*x[7] - x[195]*x[295] - x[197]*x[297] - x[199]*x[299] - x[201]*x[301] - x[203]*x[303] == 0)
    m.Equation(12.6*x[513] - x[196]*x[296] - x[198]*x[298] - x[200]*x[300] - x[202]*x[302] - x[204]*x[304] == 0)
    m.Equation(17.7*x[9] - x[205]*x[305] - x[207]*x[307] - x[209]*x[309] - x[211]*x[311] - x[213]*x[313] == 0)
    m.Equation(17.7*x[514] - x[206]*x[306] - x[208]*x[308] - x[210]*x[310] - x[212]*x[312] - x[214]*x[314] == 0)
    m.Equation(7.6*x[515] - x[215]*x[315] - x[225]*x[325] - x[235]*x[335] - x[245]*x[345] - x[255]*x[355] == 0)
    m.Equation(7.6*x[10] - x[216]*x[316] - x[226]*x[326] - x[236]*x[336] - x[246]*x[346] - x[256]*x[356] == 0)
    m.Equation(6.1*x[516] - x[217]*x[317] - x[227]*x[327] - x[237]*x[337] - x[247]*x[347] - x[257]*x[357] == 0)
    m.Equation(6.1*x[12] - x[218]*x[318] - x[228]*x[328] - x[238]*x[338] - x[248]*x[348] - x[258]*x[358] == 0)
    m.Equation(8.4*x[517] - x[219]*x[319] - x[229]*x[329] - x[239]*x[339] - x[249]*x[349] - x[259]*x[359] == 0)
    m.Equation(8.4*x[14] - x[220]*x[320] - x[230]*x[330] - x[240]*x[340] - x[250]*x[350] - x[260]*x[360] == 0)
    m.Equation(17.3*x[518] - x[221]*x[321] - x[231]*x[331] - x[241]*x[341] - x[251]*x[351] - x[261]*x[361] == 0)
    m.Equation(17.3*x[16] - x[222]*x[322] - x[232]*x[332] - x[242]*x[342] - x[252]*x[352] - x[262]*x[362] == 0)
    m.Equation(13.9*x[519] - x[223]*x[323] - x[233]*x[333] - x[243]*x[343] - x[253]*x[353] - x[263]*x[363] == 0)
    m.Equation(13.9*x[18] - x[224]*x[324] - x[234]*x[334] - x[244]*x[344] - x[254]*x[354] - x[264]*x[364] == 0)
    m.Equation(x[365] - (x[80] - x[81])/m.log(x[80]/(x[81] + 1e-06)) == 0)
    m.Equation(x[366] - (x[81] - x[82])/m.log(x[81]/(x[82] + 1e-06)) == 0)
    m.Equation(x[367] - (x[83] - x[84])/m.log(x[83]/(x[84] + 1e-06)) == 0)
    m.Equation(x[368] - (x[84] - x[85])/m.log(x[84]/(x[85] + 1e-06)) == 0)
    m.Equation(x[369] - (x[86] - x[87])/m.log(x[86]/(x[87] + 1e-06)) == 0)
    m.Equation(x[370] - (x[87] - x[88])/m.log(x[87]/(x[88] + 1e-06)) == 0)
    m.Equation(x[371] - (x[89] - x[90])/m.log(x[89]/(x[90] + 1e-06)) == 0)
    m.Equation(x[372] - (x[90] - x[91])/m.log(x[90]/(x[91] + 1e-06)) == 0)
    m.Equation(x[373] - (x[92] - x[93])/m.log(x[92]/(x[93] + 1e-06)) == 0)
    m.Equation(x[374] - (x[93] - x[94])/m.log(x[93]/(x[94] + 1e-06)) == 0)
    m.Equation(x[375] - (x[95] - x[96])/m.log(x[95]/(x[96] + 1e-06)) == 0)
    m.Equation(x[376] - (x[96] - x[97])/m.log(x[96]/(x[97] + 1e-06)) == 0)
    m.Equation(x[377] - (x[98] - x[99])/m.log(x[98]/(x[99] + 1e-06)) == 0)
    m.Equation(x[378] - (x[99] - x[100])/m.log(x[99]/(x[100] + 1e-06)) == 0)
    m.Equation(x[379] - (x[101] - x[102])/m.log(x[101]/(x[102] + 1e-06)) == 0)
    m.Equation(x[380] - (x[102] - x[103])/m.log(x[102]/(x[103] + 1e-06)) == 0)
    m.Equation(x[381] - (x[104] - x[105])/m.log(x[104]/(x[105] + 1e-06)) == 0)
    m.Equation(x[382] - (x[105] - x[106])/m.log(x[105]/(x[106] + 1e-06)) == 0)
    m.Equation(x[383] - (x[107] - x[108])/m.log(x[107]/(x[108] + 1e-06)) == 0)
    m.Equation(x[384] - (x[108] - x[109])/m.log(x[108]/(x[109] + 1e-06)) == 0)
    m.Equation(x[385] - (x[110] - x[111])/m.log(x[110]/(x[111] + 1e-06)) == 0)
    m.Equation(x[386] - (x[111] - x[112])/m.log(x[111]/(x[112] + 1e-06)) == 0)
    m.Equation(x[387] - (x[113] - x[114])/m.log(x[113]/(x[114] + 1e-06)) == 0)
    m.Equation(x[388] - (x[114] - x[115])/m.log(x[114]/(x[115] + 1e-06)) == 0)
    m.Equation(x[389] - (x[116] - x[117])/m.log(x[116]/(x[117] + 1e-06)) == 0)
    m.Equation(x[390] - (x[117] - x[118])/m.log(x[117]/(x[118] + 1e-06)) == 0)
    m.Equation(x[391] - (x[119] - x[120])/m.log(x[119]/(x[120] + 1e-06)) == 0)
    m.Equation(x[392] - (x[120] - x[121])/m.log(x[120]/(x[121] + 1e-06)) == 0)
    m.Equation(x[393] - (x[122] - x[123])/m.log(x[122]/(x[123] + 1e-06)) == 0)
    m.Equation(x[394] - (x[123] - x[124])/m.log(x[123]/(x[124] + 1e-06)) == 0)
    m.Equation(x[395] - (x[125] - x[126])/m.log(x[125]/(x[126] + 1e-06)) == 0)
    m.Equation(x[396] - (x[126] - x[127])/m.log(x[126]/(x[127] + 1e-06)) == 0)
    m.Equation(x[397] - (x[128] - x[129])/m.log(x[128]/(x[129] + 1e-06)) == 0)
    m.Equation(x[398] - (x[129] - x[130])/m.log(x[129]/(x[130] + 1e-06)) == 0)
    m.Equation(x[399] - (x[131] - x[132])/m.log(x[131]/(x[132] + 1e-06)) == 0)
    m.Equation(x[400] - (x[132] - x[133])/m.log(x[132]/(x[133] + 1e-06)) == 0)
    m.Equation(x[401] - (x[134] - x[135])/m.log(x[134]/(x[135] + 1e-06)) == 0)
    m.Equation(x[402] - (x[135] - x[136])/m.log(x[135]/(x[136] + 1e-06)) == 0)
    m.Equation(x[403] - (x[137] - x[138])/m.log(x[137]/(x[138] + 1e-06)) == 0)
    m.Equation(x[404] - (x[138] - x[139])/m.log(x[138]/(x[139] + 1e-06)) == 0)
    m.Equation(x[405] - (x[140] - x[141])/m.log(x[140]/(x[141] + 1e-06)) == 0)
    m.Equation(x[406] - (x[141] - x[142])/m.log(x[141]/(x[142] + 1e-06)) == 0)
    m.Equation(x[407] - (x[143] - x[144])/m.log(x[143]/(x[144] + 1e-06)) == 0)
    m.Equation(x[408] - (x[144] - x[145])/m.log(x[144]/(x[145] + 1e-06)) == 0)
    m.Equation(x[409] - (x[146] - x[147])/m.log(x[146]/(x[147] + 1e-06)) == 0)
    m.Equation(x[410] - (x[147] - x[148])/m.log(x[147]/(x[148] + 1e-06)) == 0)
    m.Equation(x[411] - (x[149] - x[150])/m.log(x[149]/(x[150] + 1e-06)) == 0)
    m.Equation(x[412] - (x[150] - x[151])/m.log(x[150]/(x[151] + 1e-06)) == 0)
    m.Equation(x[413] - (x[152] - x[153])/m.log(x[152]/(x[153] + 1e-06)) == 0)
    m.Equation(x[414] - (x[153] - x[154])/m.log(x[153]/(x[154] + 1e-06)) == 0)
    m.Equation(x[425] - 1.17647058823529*x[20]/(x[365] + 0.01) == 0)
    m.Equation(x[426] - 1.17647058823529*x[21]/(x[366] + 0.01) == 0)
    m.Equation(x[428] - 1.17647058823529*x[22]/(x[367] + 0.01) == 0)
    m.Equation(x[429] - 1.17647058823529*x[23]/(x[368] + 0.01) == 0)
    m.Equation(x[431] - 1.17647058823529*x[24]/(x[369] + 0.01) == 0)
    m.Equation(x[432] - 1.17647058823529*x[25]/(x[370] + 0.01) == 0)
    m.Equation(x[434] - 1.17647058823529*x[26]/(x[371] + 0.01) == 0)
    m.Equation(x[435] - 1.17647058823529*x[27]/(x[372] + 0.01) == 0)
    m.Equation(x[437] - 1.17647058823529*x[28]/(x[373] + 0.01) == 0)
    m.Equation(x[438] - 1.17647058823529*x[29]/(x[374] + 0.01) == 0)
    m.Equation(x[440] - 1.17647058823529*x[30]/(x[375] + 0.01) == 0)
    m.Equation(x[441] - 1.17647058823529*x[31]/(x[376] + 0.01) == 0)
    m.Equation(x[443] - 1.17647058823529*x[32]/(x[377] + 0.01) == 0)
    m.Equation(x[444] - 1.17647058823529*x[33]/(x[378] + 0.01) == 0)
    m.Equation(x[446] - 1.17647058823529*x[34]/(x[379] + 0.01) == 0)
    m.Equation(x[447] - 1.17647058823529*x[35]/(x[380] + 0.01) == 0)
    m.Equation(x[449] - 1.17647058823529*x[36]/(x[381] + 0.01) == 0)
    m.Equation(x[450] - 1.17647058823529*x[37]/(x[382] + 0.01) == 0)
    m.Equation(x[452] - 1.17647058823529*x[38]/(x[383] + 0.01) == 0)
    m.Equation(x[453] - 1.17647058823529*x[39]/(x[384] + 0.01) == 0)
    m.Equation(x[455] - 1.17647058823529*x[40]/(x[385] + 0.01) == 0)
    m.Equation(x[456] - 1.17647058823529*x[41]/(x[386] + 0.01) == 0)
    m.Equation(x[458] - 1.17647058823529*x[42]/(x[387] + 0.01) == 0)
    m.Equation(x[459] - 1.17647058823529*x[43]/(x[388] + 0.01) == 0)
    m.Equation(x[461] - 1.17647058823529*x[44]/(x[389] + 0.01) == 0)
    m.Equation(x[462] - 1.17647058823529*x[45]/(x[390] + 0.01) == 0)
    m.Equation(x[464] - 1.17647058823529*x[46]/(x[391] + 0.01) == 0)
    m.Equation(x[465] - 1.17647058823529*x[47]/(x[392] + 0.01) == 0)
    m.Equation(x[467] - 1.17647058823529*x[48]/(x[393] + 0.01) == 0)
    m.Equation(x[468] - 1.17647058823529*x[49]/(x[394] + 0.01) == 0)
    m.Equation(x[470] - 1.17647058823529*x[50]/(x[395] + 0.01) == 0)
    m.Equation(x[471] - 1.17647058823529*x[51]/(x[396] + 0.01) == 0)
    m.Equation(x[473] - 1.17647058823529*x[52]/(x[397] + 0.01) == 0)
    m.Equation(x[474] - 1.17647058823529*x[53]/(x[398] + 0.01) == 0)
    m.Equation(x[476] - 1.17647058823529*x[54]/(x[399] + 0.01) == 0)
    m.Equation(x[477] - 1.17647058823529*x[55]/(x[400] + 0.01) == 0)
    m.Equation(x[479] - 1.17647058823529*x[56]/(x[401] + 0.01) == 0)
    m.Equation(x[480] - 1.17647058823529*x[57]/(x[402] + 0.01) == 0)
    m.Equation(x[482] - 1.17647058823529*x[58]/(x[403] + 0.01) == 0)
    m.Equation(x[483] - 1.17647058823529*x[59]/(x[404] + 0.01) == 0)
    m.Equation(x[485] - 1.17647058823529*x[60]/(x[405] + 0.01) == 0)
    m.Equation(x[486] - 1.17647058823529*x[61]/(x[406] + 0.01) == 0)
    m.Equation(x[488] - 1.17647058823529*x[62]/(x[407] + 0.01) == 0)
    m.Equation(x[489] - 1.17647058823529*x[63]/(x[408] + 0.01) == 0)
    m.Equation(x[491] - 1.17647058823529*x[64]/(x[409] + 0.01) == 0)
    m.Equation(x[492] - 1.17647058823529*x[65]/(x[410] + 0.01) == 0)
    m.Equation(x[494] - 1.17647058823529*x[66]/(x[411] + 0.01) == 0)
    m.Equation(x[495] - 1.17647058823529*x[67]/(x[412] + 0.01) == 0)
    m.Equation(x[497] - 1.17647058823529*x[68]/(x[413] + 0.01) == 0)
    m.Equation(x[498] - 1.17647058823529*x[69]/(x[414] + 0.01) == 0)
    m.Equation(x[415] - (x[155] - 68.3)/m.log(0.0146412882190148*x[155]) == 0)
    m.Equation(x[416] - (x[156] - 112.8)/m.log(0.00886524814835773*x[156]) == 0)
    m.Equation(x[417] - (x[157] - 40.6)/m.log(0.0246305412652576*x[157]) == 0)
    m.Equation(x[418] - (x[158] - 123.9)/m.log(0.00807102495503612*x[158]) == 0)
    m.Equation(x[419] - (x[159] - 40.6)/m.log(0.0246305412652576*x[159]) == 0)
    m.Equation(x[420] - (x[160] - 80)/m.log(0.01249999984375*x[160]) == 0)
    m.Equation(x[421] - (x[161] - 18.3)/m.log(0.0546448057571144*x[161]) == 0)
    m.Equation(x[422] - (x[162] - 18.9)/m.log(0.0529100501105793*x[162]) == 0)
    m.Equation(x[423] - (x[163] - 63.3)/m.log(0.0157977880600665*x[163]) == 0)
    m.Equation(x[424] - (x[164] - 35.6)/m.log(0.0280898868514077*x[164]) == 0)
    m.Equation(x[500] - 1.17647058823529*x[70]/(x[415] + 0.01) == 0)
    m.Equation(x[501] - 1.17647058823529*x[71]/(x[416] + 0.01) == 0)
    m.Equation(x[502] - 1.17647058823529*x[72]/(x[417] + 0.01) == 0)
    m.Equation(x[503] - 1.17647058823529*x[73]/(x[418] + 0.01) == 0)
    m.Equation(x[504] - 1.17647058823529*x[74]/(x[419] + 0.01) == 0)
    m.Equation(x[505] - 0.882352941176471*x[75]/(x[420] + 0.01) == 0)
    m.Equation(x[506] - 0.882352941176471*x[76]/(x[421] + 0.01) == 0)
    m.Equation(x[507] - 0.882352941176471*x[77]/(x[422] + 0.01) == 0)
    m.Equation(x[508] - 0.882352941176471*x[78]/(x[423] + 0.01) == 0)
    m.Equation(x[509] - 0.882352941176471*x[79]/(x[424] + 0.01) == 0)
    m.Equation(8.8*x[0] - 8.8*x[1] - x[20] - x[22] - x[24] - x[26] - x[28] == 0)
    m.Equation(8.8*x[1] - x[21] - x[23] - x[25] - x[27] - x[29] - 8.8*x[510] == 0)
    m.Equation(10.6*x[2] - 10.6*x[3] - x[30] - x[32] - x[34] - x[36] - x[38] == 0)
    m.Equation(10.6*x[3] - x[31] - x[33] - x[35] - x[37] - x[39] - 10.6*x[511] == 0)
    m.Equation(14.8*x[4] - 14.8*x[5] - x[40] - x[42] - x[44] - x[46] - x[48] == 0)
    m.Equation(14.8*x[5] - x[41] - x[43] - x[45] - x[47] - x[49] - 14.8*x[512] == 0)
    m.Equation(12.6*x[6] - 12.6*x[7] - x[50] - x[52] - x[54] - x[56] - x[58] == 0)
    m.Equation(12.6*x[7] - x[51] - x[53] - x[55] - x[57] - x[59] - 12.6*x[513] == 0)
    m.Equation(17.7*x[8] - 17.7*x[9] - x[60] - x[62] - x[64] - x[66] - x[68] == 0)
    m.Equation(17.7*x[9] - x[61] - x[63] - x[65] - x[67] - x[69] - 17.7*x[514] == 0)
    m.Equation(7.6*x[515] - 7.6*x[10] - x[20] - x[30] - x[40] - x[50] - x[60] == 0)
    m.Equation(7.6*x[10] - 7.6*x[11] - x[21] - x[31] - x[41] - x[51] - x[61] == 0)
    m.Equation(6.1*x[516] - 6.1*x[12] - x[22] - x[32] - x[42] - x[52] - x[62] == 0)
    m.Equation(6.1*x[12] - 6.1*x[13] - x[23] - x[33] - x[43] - x[53] - x[63] == 0)
    m.Equation(8.4*x[517] - 8.4*x[14] - x[24] - x[34] - x[44] - x[54] - x[64] == 0)
    m.Equation(8.4*x[14] - 8.4*x[15] - x[25] - x[35] - x[45] - x[55] - x[65] == 0)
    m.Equation(17.3*x[518] - 17.3*x[16] - x[26] - x[36] - x[46] - x[56] - x[66] == 0)
    m.Equation(17.3*x[16] - 17.3*x[17] - x[27] - x[37] - x[47] - x[57] - x[67] == 0)
    m.Equation(13.9*x[519] - 13.9*x[18] - x[28] - x[38] - x[48] - x[58] - x[68] == 0)
    m.Equation(13.9*x[18] - 13.9*x[19] - x[29] - x[39] - x[49] - x[59] - x[69] == 0)
    m.Equation(8.8*x[510] - x[70] == 821.04)
    m.Equation(10.6*x[511] - x[71] == 1460.68)
    m.Equation(14.8*x[512] - x[72] == 970.88)
    m.Equation(12.6*x[513] - x[73] == 1876.14)
    m.Equation(17.7*x[514] - x[74] == 1161.12)
    m.Equation(-x[20] - x[21] - x[22] - x[23] - x[24] - x[25] - x[26] - x[27] - x[28] - x[29] - x[70] == -586.96)
    m.Equation(-x[30] - x[31] - x[32] - x[33] - x[34] - x[35] - x[36] - x[37] - x[38] - x[39] - x[71] == -1177.66)
    m.Equation(-x[40] - x[41] - x[42] - x[43] - x[44] - x[45] - x[46] - x[47] - x[48] - x[49] - x[72] == -2384.28)
    m.Equation(-x[50] - x[51] - x[52] - x[53] - x[54] - x[55] - x[56] - x[57] - x[58] - x[59] - x[73] == -1539.72)
    m.Equation(-x[60] - x[61] - x[62] - x[63] - x[64] - x[65] - x[66] - x[67] - x[68] - x[69] - x[74] == -2359.41)
    m.Equation(-x[75] - 7.6*x[515] == -1216)
    m.Equation(-x[76] - 6.1*x[516] == -1352.37)
    m.Equation(-x[77] - 8.4*x[517] == -1857.24)
    m.Equation(-x[78] - 17.3*x[518] == -3056.91)
    m.Equation(-x[79] - 13.9*x[519] == -2841.16)
    m.Equation(-x[20] - x[21] - x[30] - x[31] - x[40] - x[41] - x[50] - x[51] - x[60] - x[61] - x[75] == -760)
    m.Equation(-x[22] - x[23] - x[32] - x[33] - x[42] - x[43] - x[52] - x[53] - x[62] - x[63] - x[76] == -647.21)
    m.Equation(-x[24] - x[25] - x[34] - x[35] - x[44] - x[45] - x[54] - x[55] - x[64] - x[65] - x[77] == -1539.72)
    m.Equation(-x[26] - x[27] - x[36] - x[37] - x[46] - x[47] - x[56] - x[57] - x[66] - x[67] - x[78] == -1634.85)
    m.Equation(-x[28] - x[29] - x[38] - x[39] - x[48] - x[49] - x[58] - x[59] - x[68] - x[69] - x[79] == -1544.29)
    m.Equation(x[0] - x[1] >= 0)
    m.Equation(x[1] - x[510] >= 0)
    m.Equation(x[2] - x[3] >= 0)
    m.Equation(x[3] - x[511] >= 0)
    m.Equation(x[4] - x[5] >= 0)
    m.Equation(x[5] - x[512] >= 0)
    m.Equation(x[6] - x[7] >= 0)
    m.Equation(x[7] - x[513] >= 0)
    m.Equation(x[8] - x[9] >= 0)
    m.Equation(x[9] - x[514] >= 0)
    m.Equation(x[515] - x[10] >= 0)
    m.Equation(x[10] - x[11] >= 0)
    m.Equation(x[516] - x[12] >= 0)
    m.Equation(x[12] - x[13] >= 0)
    m.Equation(x[517] - x[14] >= 0)
    m.Equation(x[14] - x[15] >= 0)
    m.Equation(x[518] - x[16] >= 0)
    m.Equation(x[16] - x[17] >= 0)
    m.Equation(x[519] - x[18] >= 0)
    m.Equation(x[18] - x[19] >= 0)
    m.Equation(x[510] >= 93.3)
    m.Equation(x[511] >= 137.8)
    m.Equation(x[512] >= 65.6)
    m.Equation(x[513] >= 148.9)
    m.Equation(x[514] >= 65.6)
    m.Equation(-x[515] >= -160)
    m.Equation(-x[516] >= -221.7)
    m.Equation(-x[517] >= -221.1)
    m.Equation(-x[518] >= -176.7)
    m.Equation(-x[519] >= -204.4)
    m.Equation(-x[0] == -160)
    m.Equation(-x[2] == -248.9)
    m.Equation(-x[4] == -226.7)
    m.Equation(-x[6] == -271.1)
    m.Equation(-x[8] == -198.9)
    m.Equation(-x[11] == -60)
    m.Equation(-x[13] == -115.6)
    m.Equation(-x[15] == -37.8)
    m.Equation(-x[17] == -82.2)
    m.Equation(-x[19] == -93.3)
    m.Equation(-x[165] - x[167] - x[169] - x[171] - x[173] == -8.8)
    m.Equation(-x[166] - x[168] - x[170] - x[172] - x[174] == -8.8)
    m.Equation(-x[175] - x[177] - x[179] - x[181] - x[183] == -10.6)
    m.Equation(-x[176] - x[178] - x[180] - x[182] - x[184] == -10.6)
    m.Equation(-x[185] - x[187] - x[189] - x[191] - x[193] == -14.8)
    m.Equation(-x[186] - x[188] - x[190] - x[192] - x[194] == -14.8)
    m.Equation(-x[195] - x[197] - x[199] - x[201] - x[203] == -12.6)
    m.Equation(-x[196] - x[198] - x[200] - x[202] - x[204] == -12.6)
    m.Equation(-x[205] - x[207] - x[209] - x[211] - x[213] == -17.7)
    m.Equation(-x[206] - x[208] - x[210] - x[212] - x[214] == -17.7)
    m.Equation(-x[215] - x[225] - x[235] - x[245] - x[255] == -7.6)
    m.Equation(-x[216] - x[226] - x[236] - x[246] - x[256] == -7.6)
    m.Equation(-x[217] - x[227] - x[237] - x[247] - x[257] == -6.1)
    m.Equation(-x[218] - x[228] - x[238] - x[248] - x[258] == -6.1)
    m.Equation(-x[219] - x[229] - x[239] - x[249] - x[259] == -8.4)
    m.Equation(-x[220] - x[230] - x[240] - x[250] - x[260] == -8.4)
    m.Equation(-x[221] - x[231] - x[241] - x[251] - x[261] == -17.3)
    m.Equation(-x[222] - x[232] - x[242] - x[252] - x[262] == -17.3)
    m.Equation(-x[223] - x[233] - x[243] - x[253] - x[263] == -13.9)
    m.Equation(-x[224] - x[234] - x[244] - x[254] - x[264] == -13.9)
    m.Equation(x[20] - 586.96*x[520] <= 0)
    m.Equation(x[21] - 586.96*x[521] <= 0)
    m.Equation(x[22] - 586.96*x[522] <= 0)
    m.Equation(x[23] - 586.96*x[523] <= 0)
    m.Equation(x[24] - 586.96*x[524] <= 0)
    m.Equation(x[25] - 586.96*x[525] <= 0)
    m.Equation(x[26] - 586.96*x[526] <= 0)
    m.Equation(x[27] - 586.96*x[527] <= 0)
    m.Equation(x[28] - 586.96*x[528] <= 0)
    m.Equation(x[29] - 586.96*x[529] <= 0)
    m.Equation(x[30] - 760*x[530] <= 0)
    m.Equation(x[31] - 760*x[531] <= 0)
    m.Equation(x[32] - 647.21*x[532] <= 0)
    m.Equation(x[33] - 647.21*x[533] <= 0)
    m.Equation(x[34] - 1177.66*x[534] <= 0)
    m.Equation(x[35] - 1177.66*x[535] <= 0)
    m.Equation(x[36] - 1177.66*x[536] <= 0)
    m.Equation(x[37] - 1177.66*x[537] <= 0)
    m.Equation(x[38] - 1177.66*x[538] <= 0)
    m.Equation(x[39] - 1177.66*x[539] <= 0)
    m.Equation(x[40] - 760*x[540] <= 0)
    m.Equation(x[41] - 760*x[541] <= 0)
    m.Equation(x[42] - 647.21*x[542] <= 0)
    m.Equation(x[43] - 647.21*x[543] <= 0)
    m.Equation(x[44] - 1539.72*x[544] <= 0)
    m.Equation(x[45] - 1539.72*x[545] <= 0)
    m.Equation(x[46] - 1634.85*x[546] <= 0)
    m.Equation(x[47] - 1634.85*x[547] <= 0)
    m.Equation(x[48] - 1544.29*x[548] <= 0)
    m.Equation(x[49] - 1544.29*x[549] <= 0)
    m.Equation(x[50] - 760*x[550] <= 0)
    m.Equation(x[51] - 760*x[551] <= 0)
    m.Equation(x[52] - 647.21*x[552] <= 0)
    m.Equation(x[53] - 647.21*x[553] <= 0)
    m.Equation(x[54] - 1539.72*x[554] <= 0)
    m.Equation(x[55] - 1539.72*x[555] <= 0)
    m.Equation(x[56] - 1539.72*x[556] <= 0)
    m.Equation(x[57] - 1539.72*x[557] <= 0)
    m.Equation(x[58] - 1539.72*x[558] <= 0)
    m.Equation(x[59] - 1539.72*x[559] <= 0)
    m.Equation(x[60] - 760*x[560] <= 0)
    m.Equation(x[61] - 760*x[561] <= 0)
    m.Equation(x[62] - 647.21*x[562] <= 0)
    m.Equation(x[63] - 647.21*x[563] <= 0)
    m.Equation(x[64] - 1539.72*x[564] <= 0)
    m.Equation(x[65] - 1539.72*x[565] <= 0)
    m.Equation(x[66] - 1634.85*x[566] <= 0)
    m.Equation(x[67] - 1634.85*x[567] <= 0)
    m.Equation(x[68] - 1544.29*x[568] <= 0)
    m.Equation(x[69] - 1544.29*x[569] <= 0)
    m.Equation(x[75] - 760*x[575] <= 0)
    m.Equation(x[76] - 647.21*x[576] <= 0)
    m.Equation(x[77] - 1539.72*x[577] <= 0)
    m.Equation(x[78] - 1634.85*x[578] <= 0)
    m.Equation(x[79] - 1544.29*x[579] <= 0)
    m.Equation(x[70] - 586.96*x[570] <= 0)
    m.Equation(x[71] - 1177.66*x[571] <= 0)
    m.Equation(x[72] - 2384.28*x[572] <= 0)
    m.Equation(x[73] - 1539.72*x[573] <= 0)
    m.Equation(x[74] - 2359.41*x[574] <= 0)
    m.Equation(x[80] - x[0] + x[515] + 66.7*x[520] <= 66.7)
    m.Equation(x[10] - x[1] + x[81] + 66.7*x[521] <= 66.7)
    m.Equation(x[83] - x[0] + x[516] + 128.4*x[522] <= 128.4)
    m.Equation(x[12] - x[1] + x[84] + 128.4*x[523] <= 128.4)
    m.Equation(x[86] - x[0] + x[517] + 127.8*x[524] <= 127.8)
    m.Equation(x[14] - x[1] + x[87] + 127.8*x[525] <= 127.8)
    m.Equation(x[89] - x[0] + x[518] + 83.4*x[526] <= 83.4)
    m.Equation(x[16] - x[1] + x[90] + 83.4*x[527] <= 83.4)
    m.Equation(x[92] - x[0] + x[519] + 111.1*x[528] <= 111.1)
    m.Equation(x[18] - x[1] + x[93] + 111.1*x[529] <= 111.1)
    m.Equation(x[95] - x[2] + x[515] + 22.2*x[530] <= 22.2)
    m.Equation(x[10] - x[3] + x[96] + 22.2*x[531] <= 22.2)
    m.Equation(x[98] - x[2] + x[516] + 83.9*x[532] <= 83.9)
    m.Equation(x[12] - x[3] + x[99] + 83.9*x[533] <= 83.9)
    m.Equation(x[101] - x[2] + x[517] + 83.3*x[534] <= 83.3)
    m.Equation(x[14] - x[3] + x[102] + 83.3*x[535] <= 83.3)
    m.Equation(x[104] - x[2] + x[518] + 38.9*x[536] <= 38.9)
    m.Equation(x[16] - x[3] + x[105] + 38.9*x[537] <= 38.9)
    m.Equation(x[107] - x[2] + x[519] + 66.6*x[538] <= 66.6)
    m.Equation(x[18] - x[3] + x[108] + 66.6*x[539] <= 66.6)
    m.Equation(x[110] - x[4] + x[515] + 94.4*x[540] <= 94.4)
    m.Equation(x[10] - x[5] + x[111] + 94.4*x[541] <= 94.4)
    m.Equation(x[113] - x[4] + x[516] + 156.1*x[542] <= 156.1)
    m.Equation(x[12] - x[5] + x[114] + 156.1*x[543] <= 156.1)
    m.Equation(x[116] - x[4] + x[517] + 155.5*x[544] <= 155.5)
    m.Equation(x[14] - x[5] + x[117] + 155.5*x[545] <= 155.5)
    m.Equation(x[119] - x[4] + x[518] + 111.1*x[546] <= 111.1)
    m.Equation(x[16] - x[5] + x[120] + 111.1*x[547] <= 111.1)
    m.Equation(x[122] - x[4] + x[519] + 138.8*x[548] <= 138.8)
    m.Equation(x[18] - x[5] + x[123] + 138.8*x[549] <= 138.8)
    m.Equation(x[125] - x[6] + x[515] + 11.1*x[550] <= 11.1)
    m.Equation(x[10] - x[7] + x[126] + 11.1*x[551] <= 11.1)
    m.Equation(x[128] - x[6] + x[516] + 72.8*x[552] <= 72.8)
    m.Equation(x[12] - x[7] + x[129] + 72.8*x[553] <= 72.8)
    m.Equation(x[131] - x[6] + x[517] + 72.2*x[554] <= 72.2)
    m.Equation(x[14] - x[7] + x[132] + 72.2*x[555] <= 72.2)
    m.Equation(x[134] - x[6] + x[518] + 27.8*x[556] <= 27.8)
    m.Equation(x[16] - x[7] + x[135] + 27.8*x[557] <= 27.8)
    m.Equation(x[137] - x[6] + x[519] + 55.5*x[558] <= 55.5)
    m.Equation(x[18] - x[7] + x[138] + 55.5*x[559] <= 55.5)
    m.Equation(x[140] - x[8] + x[515] + 94.4*x[560] <= 94.4)
    m.Equation(x[10] - x[9] + x[141] + 94.4*x[561] <= 94.4)
    m.Equation(x[143] - x[8] + x[516] + 156.1*x[562] <= 156.1)
    m.Equation(x[12] - x[9] + x[144] + 156.1*x[563] <= 156.1)
    m.Equation(x[146] - x[8] + x[517] + 155.5*x[564] <= 155.5)
    m.Equation(x[14] - x[9] + x[147] + 155.5*x[565] <= 155.5)
    m.Equation(x[149] - x[8] + x[518] + 111.1*x[566] <= 111.1)
    m.Equation(x[16] - x[9] + x[150] + 111.1*x[567] <= 111.1)
    m.Equation(x[152] - x[8] + x[519] + 138.8*x[568] <= 138.8)
    m.Equation(x[18] - x[9] + x[153] + 138.8*x[569] <= 138.8)
    m.Equation(x[10] - x[1] + x[81] + 66.7*x[520] <= 66.7)
    m.Equation(x[11] + x[82] - x[510] + 66.7*x[521] <= 66.7)
    m.Equation(x[12] - x[1] + x[84] + 128.4*x[522] <= 128.4)
    m.Equation(x[13] + x[85] - x[510] + 128.4*x[523] <= 128.4)
    m.Equation(x[14] - x[1] + x[87] + 127.8*x[524] <= 127.8)
    m.Equation(x[15] + x[88] - x[510] + 127.8*x[525] <= 127.8)
    m.Equation(x[16] - x[1] + x[90] + 83.4*x[526] <= 83.4)
    m.Equation(x[17] + x[91] - x[510] + 83.4*x[527] <= 83.4)
    m.Equation(x[18] - x[1] + x[93] + 111.1*x[528] <= 111.1)
    m.Equation(x[19] + x[94] - x[510] + 111.1*x[529] <= 111.1)
    m.Equation(x[10] - x[3] + x[96] + 22.2*x[530] <= 22.2)
    m.Equation(x[11] + x[97] - x[511] + 22.2*x[531] <= 22.2)
    m.Equation(x[12] - x[3] + x[99] + 83.9*x[532] <= 83.9)
    m.Equation(x[13] + x[100] - x[511] + 83.9*x[533] <= 83.9)
    m.Equation(x[14] - x[3] + x[102] + 83.3*x[534] <= 83.3)
    m.Equation(x[15] + x[103] - x[511] + 83.3*x[535] <= 83.3)
    m.Equation(x[16] - x[3] + x[105] + 38.9*x[536] <= 38.9)
    m.Equation(x[17] + x[106] - x[511] + 38.9*x[537] <= 38.9)
    m.Equation(x[18] - x[3] + x[108] + 66.6*x[538] <= 66.6)
    m.Equation(x[19] + x[109] - x[511] + 66.6*x[539] <= 66.6)
    m.Equation(x[10] - x[5] + x[111] + 94.4*x[540] <= 94.4)
    m.Equation(x[11] + x[112] - x[512] + 94.4*x[541] <= 94.4)
    m.Equation(x[12] - x[5] + x[114] + 156.1*x[542] <= 156.1)
    m.Equation(x[13] + x[115] - x[512] + 156.1*x[543] <= 156.1)
    m.Equation(x[14] - x[5] + x[117] + 155.5*x[544] <= 155.5)
    m.Equation(x[15] + x[118] - x[512] + 155.5*x[545] <= 155.5)
    m.Equation(x[16] - x[5] + x[120] + 111.1*x[546] <= 111.1)
    m.Equation(x[17] + x[121] - x[512] + 111.1*x[547] <= 111.1)
    m.Equation(x[18] - x[5] + x[123] + 138.8*x[548] <= 138.8)
    m.Equation(x[19] + x[124] - x[512] + 138.8*x[549] <= 138.8)
    m.Equation(x[10] - x[7] + x[126] + 11.1*x[550] <= 11.1)
    m.Equation(x[11] + x[127] - x[513] + 11.1*x[551] <= 11.1)
    m.Equation(x[12] - x[7] + x[129] + 72.8*x[552] <= 72.8)
    m.Equation(x[13] + x[130] - x[513] + 72.8*x[553] <= 72.8)
    m.Equation(x[14] - x[7] + x[132] + 72.2*x[554] <= 72.2)
    m.Equation(x[15] + x[133] - x[513] + 72.2*x[555] <= 72.2)
    m.Equation(x[16] - x[7] + x[135] + 27.8*x[556] <= 27.8)
    m.Equation(x[17] + x[136] - x[513] + 27.8*x[557] <= 27.8)
    m.Equation(x[18] - x[7] + x[138] + 55.5*x[558] <= 55.5)
    m.Equation(x[19] + x[139] - x[513] + 55.5*x[559] <= 55.5)
    m.Equation(x[10] - x[9] + x[141] + 94.4*x[560] <= 94.4)
    m.Equation(x[11] + x[142] - x[514] + 94.4*x[561] <= 94.4)
    m.Equation(x[12] - x[9] + x[144] + 156.1*x[562] <= 156.1)
    m.Equation(x[13] + x[145] - x[514] + 156.1*x[563] <= 156.1)
    m.Equation(x[14] - x[9] + x[147] + 155.5*x[564] <= 155.5)
    m.Equation(x[15] + x[148] - x[514] + 155.5*x[565] <= 155.5)
    m.Equation(x[16] - x[9] + x[150] + 111.1*x[566] <= 111.1)
    m.Equation(x[17] + x[151] - x[514] + 111.1*x[567] <= 111.1)
    m.Equation(x[18] - x[9] + x[153] + 138.8*x[568] <= 138.8)
    m.Equation(x[19] + x[154] - x[514] + 138.8*x[569] <= 138.8)
    m.Equation(x[155] - x[510] <= -40)
    m.Equation(x[156] - x[511] <= -40)
    m.Equation(x[157] - x[512] <= -40)
    m.Equation(x[158] - x[513] <= -40)
    m.Equation(x[159] - x[514] <= -40)
    m.Equation(x[160] + x[515] <= 240)
    m.Equation(x[161] + x[516] <= 240)
    m.Equation(x[162] + x[517] <= 240)
    m.Equation(x[163] + x[518] <= 240)
    m.Equation(x[164] + x[519] <= 240)
    t0 = m.Intermediate(10*x[70] + 10*x[71] + 10*x[72] + 10*x[73] + 10*x[74] + 200*x[75] + 200*x[76] + 200*x[77] + 200*x[78]
        + 200*x[79] + 4000*x[520] + 4000*x[521] + 4000*x[522] + 4000*x[523] + 4000*x[524] + 4000*x[525]
        + 4000*x[526] + 4000*x[527] + 4000*x[528] + 4000*x[529] + 4000*x[530] + 4000*x[531] + 4000*x[532]
        + 4000*x[533] + 4000*x[534] + 4000*x[535] + 4000*x[536] + 4000*x[537] + 4000*x[538] + 4000*x[539]
        + 4000*x[540] + 4000*x[541] + 4000*x[542] + 4000*x[543] + 4000*x[544] + 4000*x[545] + 4000*x[546]
        + 4000*x[547] + 4000*x[548] + 4000*x[549] + 4000*x[550] + 4000*x[551] + 4000*x[552] + 4000*x[553]
        + 4000*x[554] + 4000*x[555] + 4000*x[556] + 4000*x[557] + 4000*x[558] + 4000*x[559] + 4000*x[560]
        + 4000*x[561] + 4000*x[562] + 4000*x[563] + 4000*x[564] + 4000*x[565] + 4000*x[566] + 4000*x[567]
        + 4000*x[568] + 4000*x[569] + 4000*x[570] + 4000*x[571] + 4000*x[572] + 4000*x[573] + 4000*x[574]
        + 4000*x[575] + 4000*x[576] + 4000*x[577] + 4000*x[578] + 4000*x[579] + 146*(x[425] + 0.01)**0.6
        + 146*(x[426] + 0.01)**0.6 + 146*(x[427] + 0.01)**0.6 + 146*(x[428] + 0.01)**0.6
        + 146*(x[429] + 0.01)**0.6 + 146*(x[430] + 0.01)**0.6 + 146*(x[431] + 0.01)**0.6
        + 146*(x[432] + 0.01)**0.6 + 146*(x[433] + 0.01)**0.6 + 146*(x[434] + 0.01)**0.6)
    t1 = m.Intermediate(146*(x[435] + 0.01)**0.6 + 146*(x[436] + 0.01)**0.6 + 146*(x[437] + 0.01)**0.6
        + 146*(x[438] + 0.01)**0.6 + 146*(x[439] + 0.01)**0.6 + 146*(x[440] + 0.01)**0.6
        + 146*(x[441] + 0.01)**0.6 + 146*(x[442] + 0.01)**0.6 + 146*(x[443] + 0.01)**0.6
        + 146*(x[444] + 0.01)**0.6 + 146*(x[445] + 0.01)**0.6 + 146*(x[446] + 0.01)**0.6
        + 146*(x[447] + 0.01)**0.6 + 146*(x[448] + 0.01)**0.6 + 146*(x[449] + 0.01)**0.6
        + 146*(x[450] + 0.01)**0.6 + 146*(x[451] + 0.01)**0.6 + 146*(x[452] + 0.01)**0.6
        + 146*(x[453] + 0.01)**0.6 + 146*(x[454] + 0.01)**0.6 + 146*(x[455] + 0.01)**0.6
        + 146*(x[456] + 0.01)**0.6 + 146*(x[457] + 0.01)**0.6 + 146*(x[458] + 0.01)**0.6
        + 146*(x[459] + 0.01)**0.6 + 146*(x[460] + 0.01)**0.6 + 146*(x[461] + 0.01)**0.6
        + 146*(x[462] + 0.01)**0.6 + 146*(x[463] + 0.01)**0.6 + 146*(x[464] + 0.01)**0.6
        + 146*(x[465] + 0.01)**0.6 + 146*(x[466] + 0.01)**0.6 + 146*(x[467] + 0.01)**0.6
        + 146*(x[468] + 0.01)**0.6 + 146*(x[469] + 0.01)**0.6 + 146*(x[470] + 0.01)**0.6
        + 146*(x[471] + 0.01)**0.6 + 146*(x[472] + 0.01)**0.6 + 146*(x[473] + 0.01)**0.6
        + 146*(x[474] + 0.01)**0.6 + 146*(x[475] + 0.01)**0.6 + 146*(x[476] + 0.01)**0.6
        + 146*(x[477] + 0.01)**0.6 + 146*(x[478] + 0.01)**0.6 + 146*(x[479] + 0.01)**0.6
        + 146*(x[480] + 0.01)**0.6 + 146*(x[481] + 0.01)**0.6 + 146*(x[482] + 0.01)**0.6
        + 146*(x[483] + 0.01)**0.6 + 146*(x[484] + 0.01)**0.6 + 146*(x[485] + 0.01)**0.6
        + 146*(x[486] + 0.01)**0.6 + 146*(x[487] + 0.01)**0.6 + 146*(x[488] + 0.01)**0.6
        + 146*(x[489] + 0.01)**0.6 + 146*(x[490] + 0.01)**0.6 + 146*(x[491] + 0.01)**0.6
        + 146*(x[492] + 0.01)**0.6 + 146*(x[493] + 0.01)**0.6 + 146*(x[494] + 0.01)**0.6
        + 146*(x[495] + 0.01)**0.6 + 146*(x[496] + 0.01)**0.6 + 146*(x[497] + 0.01)**0.6
        + 146*(x[498] + 0.01)**0.6 + 146*(x[499] + 0.01)**0.6 + 146*(x[500] + 0.01)**0.6
        + 146*(x[501] + 0.01)**0.6 + 146*(x[502] + 0.01)**0.6 + 146*(x[503] + 0.01)**0.6
        + 146*(x[504] + 0.01)**0.6 + 146*(x[505] + 0.01)**0.6 + 146*(x[506] + 0.01)**0.6
        + 146*(x[507] + 0.01)**0.6 + 146*(x[508] + 0.01)**0.6 + 146*(x[509] + 0.01)**0.6)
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
