"""csched2a

Set:          X2, MINLPLib
Application:  Cyclic Scheduling of Continuous Parallel Units
Type:         MINLP, minimize
Solver size:  278 variables (140 integer), 137 equations, 46 slacks
Model:        232 variables, 137 constraints (91 equalities), 564 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; functions: exp division
Reference:    -165398.7013, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       csched2a.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(28)]
    x += [m.Var(1, lb=0.01, ub=4) for _ in range(28)]
    x.append(m.Var(100, lb=0))
    x += [m.Var(0, lb=0) for _ in range(35)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(140)]
    m.Equation(300*x[56] - 1300*x[0] - 1100*x[7] - 900*x[14] - 1200*x[21] + x[57] == 0)
    m.Equation(400*x[56] - 1200*x[1] - 1050*x[8] - 800*x[15] - 1000*x[22] + x[58] == 0)
    m.Equation(300*x[56] - 1100*x[2] - 1000*x[9] - 800*x[16] - 800*x[23] + x[59] == 0)
    m.Equation(500*x[56] - 800*x[3] - 1000*x[10] - 1200*x[17] - 700*x[24] + x[60] == 0)
    m.Equation(500*x[56] - 1300*x[4] - 1200*x[11] - 1000*x[18] - 1200*x[25] + x[61] == 0)
    m.Equation(100*x[56] - 300*x[5] - 400*x[12] - 300*x[19] - 400*x[26] + x[62] == 0)
    m.Equation(600*x[56] - 700*x[6] - 600*x[13] - 850*x[20] - 600*x[27] + x[63] == 0)
    m.Equation(x[57] - 300*x[56] <= 0)
    m.Equation(x[58] - 300*x[56] <= 0)
    m.Equation(x[59] - 300*x[56] <= 0)
    m.Equation(x[60] - 300*x[56] <= 0)
    m.Equation(x[61] - 300*x[56] <= 0)
    m.Equation(x[62] - 300*x[56] <= 0)
    m.Equation(x[63] - 300*x[56] <= 0)
    m.Equation(x[28] - 0.01*x[92] - x[93] - 2*x[94] - 3*x[95] - 4*x[96] == 0)
    m.Equation(x[29] - 0.01*x[97] - x[98] - 2*x[99] - 3*x[100] - 4*x[101] == 0)
    m.Equation(x[30] - 0.01*x[102] - x[103] - 2*x[104] - 3*x[105] - 4*x[106] == 0)
    m.Equation(x[31] - 0.01*x[107] - x[108] - 2*x[109] - 3*x[110] - 4*x[111] == 0)
    m.Equation(x[32] - 0.01*x[112] - x[113] - 2*x[114] - 3*x[115] - 4*x[116] == 0)
    m.Equation(x[33] - 0.01*x[117] - x[118] - 2*x[119] - 3*x[120] - 4*x[121] == 0)
    m.Equation(x[34] - 0.01*x[122] - x[123] - 2*x[124] - 3*x[125] - 4*x[126] == 0)
    m.Equation(x[35] - 0.01*x[127] - x[128] - 2*x[129] - 3*x[130] - 4*x[131] == 0)
    m.Equation(x[36] - 0.01*x[132] - x[133] - 2*x[134] - 3*x[135] - 4*x[136] == 0)
    m.Equation(x[37] - 0.01*x[137] - x[138] - 2*x[139] - 3*x[140] - 4*x[141] == 0)
    m.Equation(x[38] - 0.01*x[142] - x[143] - 2*x[144] - 3*x[145] - 4*x[146] == 0)
    m.Equation(x[39] - 0.01*x[147] - x[148] - 2*x[149] - 3*x[150] - 4*x[151] == 0)
    m.Equation(x[40] - 0.01*x[152] - x[153] - 2*x[154] - 3*x[155] - 4*x[156] == 0)
    m.Equation(x[41] - 0.01*x[157] - x[158] - 2*x[159] - 3*x[160] - 4*x[161] == 0)
    m.Equation(x[42] - 0.01*x[162] - x[163] - 2*x[164] - 3*x[165] - 4*x[166] == 0)
    m.Equation(x[43] - 0.01*x[167] - x[168] - 2*x[169] - 3*x[170] - 4*x[171] == 0)
    m.Equation(x[44] - 0.01*x[172] - x[173] - 2*x[174] - 3*x[175] - 4*x[176] == 0)
    m.Equation(x[45] - 0.01*x[177] - x[178] - 2*x[179] - 3*x[180] - 4*x[181] == 0)
    m.Equation(x[46] - 0.01*x[182] - x[183] - 2*x[184] - 3*x[185] - 4*x[186] == 0)
    m.Equation(x[47] - 0.01*x[187] - x[188] - 2*x[189] - 3*x[190] - 4*x[191] == 0)
    m.Equation(x[48] - 0.01*x[192] - x[193] - 2*x[194] - 3*x[195] - 4*x[196] == 0)
    m.Equation(x[49] - 0.01*x[197] - x[198] - 2*x[199] - 3*x[200] - 4*x[201] == 0)
    m.Equation(x[50] - 0.01*x[202] - x[203] - 2*x[204] - 3*x[205] - 4*x[206] == 0)
    m.Equation(x[51] - 0.01*x[207] - x[208] - 2*x[209] - 3*x[210] - 4*x[211] == 0)
    m.Equation(x[52] - 0.01*x[212] - x[213] - 2*x[214] - 3*x[215] - 4*x[216] == 0)
    m.Equation(x[53] - 0.01*x[217] - x[218] - 2*x[219] - 3*x[220] - 4*x[221] == 0)
    m.Equation(x[54] - 0.01*x[222] - x[223] - 2*x[224] - 3*x[225] - 4*x[226] == 0)
    m.Equation(x[55] - 0.01*x[227] - x[228] - 2*x[229] - 3*x[230] - 4*x[231] == 0)
    m.Equation(-x[92] - x[93] - x[94] - x[95] - x[96] == -1)
    m.Equation(-x[97] - x[98] - x[99] - x[100] - x[101] == -1)
    m.Equation(-x[102] - x[103] - x[104] - x[105] - x[106] == -1)
    m.Equation(-x[107] - x[108] - x[109] - x[110] - x[111] == -1)
    m.Equation(-x[112] - x[113] - x[114] - x[115] - x[116] == -1)
    m.Equation(-x[117] - x[118] - x[119] - x[120] - x[121] == -1)
    m.Equation(-x[122] - x[123] - x[124] - x[125] - x[126] == -1)
    m.Equation(-x[127] - x[128] - x[129] - x[130] - x[131] == -1)
    m.Equation(-x[132] - x[133] - x[134] - x[135] - x[136] == -1)
    m.Equation(-x[137] - x[138] - x[139] - x[140] - x[141] == -1)
    m.Equation(-x[142] - x[143] - x[144] - x[145] - x[146] == -1)
    m.Equation(-x[147] - x[148] - x[149] - x[150] - x[151] == -1)
    m.Equation(-x[152] - x[153] - x[154] - x[155] - x[156] == -1)
    m.Equation(-x[157] - x[158] - x[159] - x[160] - x[161] == -1)
    m.Equation(-x[162] - x[163] - x[164] - x[165] - x[166] == -1)
    m.Equation(-x[167] - x[168] - x[169] - x[170] - x[171] == -1)
    m.Equation(-x[172] - x[173] - x[174] - x[175] - x[176] == -1)
    m.Equation(-x[177] - x[178] - x[179] - x[180] - x[181] == -1)
    m.Equation(-x[182] - x[183] - x[184] - x[185] - x[186] == -1)
    m.Equation(-x[187] - x[188] - x[189] - x[190] - x[191] == -1)
    m.Equation(-x[192] - x[193] - x[194] - x[195] - x[196] == -1)
    m.Equation(-x[197] - x[198] - x[199] - x[200] - x[201] == -1)
    m.Equation(-x[202] - x[203] - x[204] - x[205] - x[206] == -1)
    m.Equation(-x[207] - x[208] - x[209] - x[210] - x[211] == -1)
    m.Equation(-x[212] - x[213] - x[214] - x[215] - x[216] == -1)
    m.Equation(-x[217] - x[218] - x[219] - x[220] - x[221] == -1)
    m.Equation(-x[222] - x[223] - x[224] - x[225] - x[226] == -1)
    m.Equation(-x[227] - x[228] - x[229] - x[230] - x[231] == -1)
    m.Equation(x[64] - x[0] - 2*x[28] == 0)
    m.Equation(x[65] - x[1] - 3*x[29] == 0)
    m.Equation(x[66] - x[2] - 3*x[30] == 0)
    m.Equation(x[67] - x[3] - 3*x[31] == 0)
    m.Equation(x[68] - x[4] - x[32] == 0)
    m.Equation(x[69] - x[5] - 2*x[33] == 0)
    m.Equation(x[70] - x[6] - 3*x[34] == 0)
    m.Equation(x[71] - x[7] - 3*x[35] == 0)
    m.Equation(x[72] - x[8] - x[36] == 0)
    m.Equation(x[73] - x[9] - 2*x[37] == 0)
    m.Equation(x[74] - x[10] - 2*x[38] == 0)
    m.Equation(x[75] - x[11] - 2*x[39] == 0)
    m.Equation(x[76] - x[12] - x[40] == 0)
    m.Equation(x[77] - x[13] - x[41] == 0)
    m.Equation(x[78] - x[14] - x[42] == 0)
    m.Equation(x[79] - x[15] - 3*x[43] == 0)
    m.Equation(x[80] - x[16] - x[44] == 0)
    m.Equation(x[81] - x[17] - x[45] == 0)
    m.Equation(x[82] - x[18] - 2*x[46] == 0)
    m.Equation(x[83] - x[19] - x[47] == 0)
    m.Equation(x[84] - x[20] - 2*x[48] == 0)
    m.Equation(x[85] - x[21] - 2*x[49] == 0)
    m.Equation(x[86] - x[22] - x[50] == 0)
    m.Equation(x[87] - x[23] - 3*x[51] == 0)
    m.Equation(x[88] - x[24] - 2*x[52] == 0)
    m.Equation(x[89] - x[25] - 2*x[53] == 0)
    m.Equation(x[90] - x[26] - x[54] == 0)
    m.Equation(x[91] - x[27] - x[55] == 0)
    m.Equation(x[64] - x[56] + x[65] + x[66] + x[67] + x[68] + x[69] + x[70] <= 0)
    m.Equation(x[71] - x[56] + x[72] + x[73] + x[74] + x[75] + x[76] + x[77] <= 0)
    m.Equation(x[78] - x[56] + x[79] + x[80] + x[81] + x[82] + x[83] + x[84] <= 0)
    m.Equation(x[85] - x[56] + x[86] + x[87] + x[88] + x[89] + x[90] + x[91] <= 0)
    m.Equation(x[0] + 100*x[92] <= 100)
    m.Equation(x[1] + 100*x[97] <= 100)
    m.Equation(x[2] + 100*x[102] <= 100)
    m.Equation(x[3] + 100*x[107] <= 100)
    m.Equation(x[4] + 100*x[112] <= 100)
    m.Equation(x[5] + 100*x[117] <= 100)
    m.Equation(x[6] + 100*x[122] <= 100)
    m.Equation(x[7] + 100*x[127] <= 100)
    m.Equation(x[8] + 100*x[132] <= 100)
    m.Equation(x[9] + 100*x[137] <= 100)
    m.Equation(x[10] + 100*x[142] <= 100)
    m.Equation(x[11] + 100*x[147] <= 100)
    m.Equation(x[12] + 100*x[152] <= 100)
    m.Equation(x[13] + 100*x[157] <= 100)
    m.Equation(x[14] + 100*x[162] <= 100)
    m.Equation(x[15] + 100*x[167] <= 100)
    m.Equation(x[16] + 100*x[172] <= 100)
    m.Equation(x[17] + 100*x[177] <= 100)
    m.Equation(x[18] + 100*x[182] <= 100)
    m.Equation(x[19] + 100*x[187] <= 100)
    m.Equation(x[20] + 100*x[192] <= 100)
    m.Equation(x[21] + 100*x[197] <= 100)
    m.Equation(x[22] + 100*x[202] <= 100)
    m.Equation(x[23] + 100*x[207] <= 100)
    m.Equation(x[24] + 100*x[212] <= 100)
    m.Equation(x[25] + 100*x[217] <= 100)
    m.Equation(x[26] + 100*x[222] <= 100)
    m.Equation(x[27] + 100*x[227] <= 100)
    m.Equation(x[28] + x[35] + x[42] + x[49] >= 1)
    m.Equation(x[29] + x[36] + x[43] + x[50] >= 1)
    m.Equation(x[30] + x[37] + x[44] + x[51] >= 1)
    m.Equation(x[31] + x[38] + x[45] + x[52] >= 1)
    m.Equation(x[32] + x[39] + x[46] + x[53] >= 1)
    m.Equation(x[33] + x[40] + x[47] + x[54] >= 1)
    m.Equation(x[34] + x[41] + x[48] + x[55] >= 1)
    t0 = m.Intermediate((479700 - 479700*m.exp(-(0.1*x[0]/x[28])))*x[28] + 31980*x[0] - 100*x[28]
        + (252000 - 252000*m.exp(-(0.2*x[1]/x[29])))*x[29] + 22680*x[1] - 90*x[29]
        + (423500 - 423500*m.exp(-(0.1*x[2]/x[30])))*x[30] + 25410*x[2] - 80*x[30]
        + (157440 - 157440*m.exp(-(0.2*x[3]/x[31])))*x[31] + 19680*x[3] - 75*x[31]
        + (172108.695652174 - 172108.695652174*m.exp(-(0.23*x[4]/x[32])))*x[32] + 40950*x[4] - 90*x[32]
        + (33970.5882352941 - 33970.5882352941*m.exp(-(0.34*x[5]/x[33])))*x[33] + 8580*x[5] - 93*x[33]
        + (130200 - 130200*m.exp(-(0.2*x[6]/x[34])))*x[34] + 13440*x[6] - 78*x[34]
        + (200640 - 200640*m.exp(-(0.2*x[7]/x[35])))*x[35] + 26334*x[7] - 80*x[35]
        + (526680 - 526680*m.exp(-(0.1*x[8]/x[36])))*x[36] + 26334*x[8] - 85*x[36]
        + (212850 - 212850*m.exp(-(0.2*x[9]/x[37])))*x[37] + 29670*x[9] - 75*x[37]
        + (141360 - 141360*m.exp(-(0.25*x[10]/x[38])))*x[38] + 28500*x[10] - 90*x[38]
        + (152937.931034483 - 152937.931034483*m.exp(-(0.29*x[11]/x[39])))*x[39] + 49104*x[11] - 94*x[39]
        + (76444.4444444444 - 76444.4444444444*m.exp(-(0.27*x[12]/x[40])))*x[40] + 13932*x[12] - 78*x[40]
        + (76840 - 76840*m.exp(-(0.3*x[13]/x[41])))*x[41] + 11526*x[13] - 70*x[41]
        + (102300 - 102300*m.exp(-(0.3*x[14]/x[42])))*x[42] + 18810*x[14] - 90*x[42]
        + (170800 - 170800*m.exp(-(0.2*x[15]/x[43])))*x[43] + 17568*x[15] - 90*x[43]
        + (115200 - 115200*m.exp(-(0.3*x[16]/x[44])))*x[44] + 20160*x[16] - 90*x[44]
        + (176000 - 176000*m.exp(-(0.27*x[17]/x[45])))*x[45] + 30360*x[17] - 85*x[45]
        + (126357.142857143 - 126357.142857143*m.exp(-(0.28*x[18]/x[46])))*x[46] + 36600*x[18] - 93*x[46]
        + (45931.0344827586 - 45931.0344827586*m.exp(-(0.29*x[19]/x[47])))*x[47] + 9000*x[19] - 92*x[47]
        + (123318 - 123318*m.exp(-(0.25*x[20]/x[48])))*x[48] + 17901*x[20] - 75*x[48]
        + (223200 - 223200*m.exp(-(0.2*x[21]/x[49])))*x[49] + 28800*x[21] - 80*x[49]
        + (225000 - 225000*m.exp(-(0.2*x[22]/x[50])))*x[50] + 23750*x[22] - 90*x[50]
        + (240800 - 240800*m.exp(-(0.15*x[23]/x[51])))*x[51] + 21672*x[23] - 85*x[51]
        + (115920 - 115920*m.exp(-(0.25*x[24]/x[52])))*x[52] + 19320*x[24] - 80*x[52]
        + (133241.379310345 - 133241.379310345*m.exp(-(0.29*x[25]/x[53])))*x[53] + 42780*x[25] - 92*x[53]
        + (90763.6363636364 - 90763.6363636364*m.exp(-(0.22*x[26]/x[54])))*x[54] + 13312*x[26])
    t1 = m.Intermediate((78857.1428571429 - 78857.1428571429*m.exp(-(0.28*x[27]/x[55])))*x[55] - 85*x[54] + 11730*x[27]
        - 72*x[55])
    m.Minimize(-((t0 + t1)/x[56]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
