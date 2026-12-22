"""ex1266

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MINLP, minimize
Solver size:  234 variables (138 integer), 96 equations, 53 slacks
Model:        181 variables, 96 constraints (43 equalities), 477 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    16.3, local (Gekko with APOPT, feasible in the source model)
Checked:      model equals the source; feasible, no reference
Source:       ex1266.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=5) for _ in range(36)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(114)]
    x.append(m.Var(0, lb=0, ub=15))
    x.append(m.Var(0, lb=0, ub=12))
    x.append(m.Var(0, lb=0, ub=8))
    x.append(m.Var(0, lb=0, ub=7))
    x.append(m.Var(0, lb=0, ub=4))
    x.append(m.Var(0, lb=0, ub=2))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(24)]
    x.append(m.Var(0))
    m.Equation(x[180] - 0.1*x[144] - 0.2*x[145] - 0.3*x[146] - 0.4*x[147] - 0.5*x[148] - x[150] - x[151] - x[152]
        - x[153] - x[154] - x[155] == 0)
    m.Equation(x[0]*x[150] + x[1]*x[151] + x[2]*x[152] + x[3]*x[153] + x[4]*x[154] + x[5]*x[155] >= 8)
    m.Equation(x[6]*x[150] + x[7]*x[151] + x[8]*x[152] + x[9]*x[153] + x[10]*x[154] + x[11]*x[155] >= 16)
    m.Equation(x[12]*x[150] + x[13]*x[151] + x[14]*x[152] + x[15]*x[153] + x[16]*x[154] + x[17]*x[155] >= 12)
    m.Equation(x[18]*x[150] + x[19]*x[151] + x[20]*x[152] + x[21]*x[153] + x[22]*x[154] + x[23]*x[155] >= 7)
    m.Equation(x[24]*x[150] + x[25]*x[151] + x[26]*x[152] + x[27]*x[153] + x[28]*x[154] + x[29]*x[155] >= 14)
    m.Equation(x[30]*x[150] + x[31]*x[151] + x[32]*x[152] + x[33]*x[153] + x[34]*x[154] + x[35]*x[155] >= 16)
    m.Equation(2100*x[144] - 330*x[0] - 360*x[6] - 380*x[12] - 430*x[18] - 490*x[24] - 530*x[30] <= 0)
    m.Equation(2100*x[145] - 330*x[1] - 360*x[7] - 380*x[13] - 430*x[19] - 490*x[25] - 530*x[31] <= 0)
    m.Equation(2100*x[146] - 330*x[2] - 360*x[8] - 380*x[14] - 430*x[20] - 490*x[26] - 530*x[32] <= 0)
    m.Equation(2100*x[147] - 330*x[3] - 360*x[9] - 380*x[15] - 430*x[21] - 490*x[27] - 530*x[33] <= 0)
    m.Equation(2100*x[148] - 330*x[4] - 360*x[10] - 380*x[16] - 430*x[22] - 490*x[28] - 530*x[34] <= 0)
    m.Equation(2100*x[149] - 330*x[5] - 360*x[11] - 380*x[17] - 430*x[23] - 490*x[29] - 530*x[35] <= 0)
    m.Equation(330*x[0] + 360*x[6] + 380*x[12] + 430*x[18] + 490*x[24] + 530*x[30] - 2200*x[144] <= 0)
    m.Equation(330*x[1] + 360*x[7] + 380*x[13] + 430*x[19] + 490*x[25] + 530*x[31] - 2200*x[145] <= 0)
    m.Equation(330*x[2] + 360*x[8] + 380*x[14] + 430*x[20] + 490*x[26] + 530*x[32] - 2200*x[146] <= 0)
    m.Equation(330*x[3] + 360*x[9] + 380*x[15] + 430*x[21] + 490*x[27] + 530*x[33] - 2200*x[147] <= 0)
    m.Equation(330*x[4] + 360*x[10] + 380*x[16] + 430*x[22] + 490*x[28] + 530*x[34] - 2200*x[148] <= 0)
    m.Equation(330*x[5] + 360*x[11] + 380*x[17] + 430*x[23] + 490*x[29] + 530*x[35] - 2200*x[149] <= 0)
    m.Equation(x[144] - x[0] - x[6] - x[12] - x[18] - x[24] - x[30] <= 0)
    m.Equation(x[145] - x[1] - x[7] - x[13] - x[19] - x[25] - x[31] <= 0)
    m.Equation(x[146] - x[2] - x[8] - x[14] - x[20] - x[26] - x[32] <= 0)
    m.Equation(x[147] - x[3] - x[9] - x[15] - x[21] - x[27] - x[33] <= 0)
    m.Equation(x[148] - x[4] - x[10] - x[16] - x[22] - x[28] - x[34] <= 0)
    m.Equation(x[149] - x[5] - x[11] - x[17] - x[23] - x[29] - x[35] <= 0)
    m.Equation(x[0] + x[6] + x[12] + x[18] + x[24] + x[30] - 5*x[144] <= 0)
    m.Equation(x[1] + x[7] + x[13] + x[19] + x[25] + x[31] - 5*x[145] <= 0)
    m.Equation(x[2] + x[8] + x[14] + x[20] + x[26] + x[32] - 5*x[146] <= 0)
    m.Equation(x[3] + x[9] + x[15] + x[21] + x[27] + x[33] - 5*x[147] <= 0)
    m.Equation(x[4] + x[10] + x[16] + x[22] + x[28] + x[34] - 5*x[148] <= 0)
    m.Equation(x[5] + x[11] + x[17] + x[23] + x[29] + x[35] - 5*x[149] <= 0)
    m.Equation(x[144] - x[150] <= 0)
    m.Equation(x[145] - x[151] <= 0)
    m.Equation(x[146] - x[152] <= 0)
    m.Equation(x[147] - x[153] <= 0)
    m.Equation(x[148] - x[154] <= 0)
    m.Equation(x[149] - x[155] <= 0)
    m.Equation(x[150] - 15*x[144] <= 0)
    m.Equation(x[151] - 12*x[145] <= 0)
    m.Equation(x[152] - 8*x[146] <= 0)
    m.Equation(x[153] - 7*x[147] <= 0)
    m.Equation(x[154] - 4*x[148] <= 0)
    m.Equation(x[155] - 2*x[149] <= 0)
    m.Equation(x[150] + x[151] + x[152] + x[153] + x[154] + x[155] >= 16)
    m.Equation(x[145] - x[144] <= 0)
    m.Equation(x[146] - x[145] <= 0)
    m.Equation(x[147] - x[146] <= 0)
    m.Equation(x[148] - x[147] <= 0)
    m.Equation(x[149] - x[148] <= 0)
    m.Equation(x[151] - x[150] <= 0)
    m.Equation(x[152] - x[151] <= 0)
    m.Equation(x[153] - x[152] <= 0)
    m.Equation(x[154] - x[153] <= 0)
    m.Equation(x[155] - x[154] <= 0)
    m.Equation(x[0] - x[36] - 2*x[37] - 4*x[38] == 0)
    m.Equation(x[1] - x[39] - 2*x[40] - 4*x[41] == 0)
    m.Equation(x[2] - x[42] - 2*x[43] - 4*x[44] == 0)
    m.Equation(x[3] - x[45] - 2*x[46] - 4*x[47] == 0)
    m.Equation(x[4] - x[48] - 2*x[49] - 4*x[50] == 0)
    m.Equation(x[5] - x[51] - 2*x[52] - 4*x[53] == 0)
    m.Equation(x[6] - x[54] - 2*x[55] - 4*x[56] == 0)
    m.Equation(x[7] - x[57] - 2*x[58] - 4*x[59] == 0)
    m.Equation(x[8] - x[60] - 2*x[61] - 4*x[62] == 0)
    m.Equation(x[9] - x[63] - 2*x[64] - 4*x[65] == 0)
    m.Equation(x[10] - x[66] - 2*x[67] - 4*x[68] == 0)
    m.Equation(x[11] - x[69] - 2*x[70] - 4*x[71] == 0)
    m.Equation(x[12] - x[72] - 2*x[73] - 4*x[74] == 0)
    m.Equation(x[13] - x[75] - 2*x[76] - 4*x[77] == 0)
    m.Equation(x[14] - x[78] - 2*x[79] - 4*x[80] == 0)
    m.Equation(x[15] - x[81] - 2*x[82] - 4*x[83] == 0)
    m.Equation(x[16] - x[84] - 2*x[85] - 4*x[86] == 0)
    m.Equation(x[17] - x[87] - 2*x[88] - 4*x[89] == 0)
    m.Equation(x[18] - x[90] - 2*x[91] - 4*x[92] == 0)
    m.Equation(x[19] - x[93] - 2*x[94] - 4*x[95] == 0)
    m.Equation(x[20] - x[96] - 2*x[97] - 4*x[98] == 0)
    m.Equation(x[21] - x[99] - 2*x[100] - 4*x[101] == 0)
    m.Equation(x[22] - x[102] - 2*x[103] - 4*x[104] == 0)
    m.Equation(x[23] - x[105] - 2*x[106] - 4*x[107] == 0)
    m.Equation(x[24] - x[108] - 2*x[109] - 4*x[110] == 0)
    m.Equation(x[25] - x[111] - 2*x[112] - 4*x[113] == 0)
    m.Equation(x[26] - x[114] - 2*x[115] - 4*x[116] == 0)
    m.Equation(x[27] - x[117] - 2*x[118] - 4*x[119] == 0)
    m.Equation(x[28] - x[120] - 2*x[121] - 4*x[122] == 0)
    m.Equation(x[29] - x[123] - 2*x[124] - 4*x[125] == 0)
    m.Equation(x[30] - x[126] - 2*x[127] - 4*x[128] == 0)
    m.Equation(x[31] - x[129] - 2*x[130] - 4*x[131] == 0)
    m.Equation(x[32] - x[132] - 2*x[133] - 4*x[134] == 0)
    m.Equation(x[33] - x[135] - 2*x[136] - 4*x[137] == 0)
    m.Equation(x[34] - x[138] - 2*x[139] - 4*x[140] == 0)
    m.Equation(x[35] - x[141] - 2*x[142] - 4*x[143] == 0)
    m.Equation(x[150] - x[156] - 2*x[157] - 4*x[158] - 8*x[159] == 0)
    m.Equation(x[151] - x[160] - 2*x[161] - 4*x[162] - 8*x[163] == 0)
    m.Equation(x[152] - x[164] - 2*x[165] - 4*x[166] - 8*x[167] == 0)
    m.Equation(x[153] - x[168] - 2*x[169] - 4*x[170] - 8*x[171] == 0)
    m.Equation(x[154] - x[172] - 2*x[173] - 4*x[174] - 8*x[175] == 0)
    m.Equation(x[155] - x[176] - 2*x[177] - 4*x[178] - 8*x[179] == 0)
    m.Minimize(x[180])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
