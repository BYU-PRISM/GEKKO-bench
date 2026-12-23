"""wager

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  214 variables (84 integer), 142 equations, 58 slacks
Model:        156 variables, 142 constraints (84 equalities), 292 linear or quadratic nonzeros
Features:     nonconvex; mixed binary and integer; quadratic constraints; nonlinear constraints; functions:
              division
Reference:    20339.43184, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       wager.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(24)]
    x += [m.Var(0, lb=-12000, ub=12000) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(18)]
    x += [m.Var(1, lb=0, ub=1, integer=integer) for _ in range(12)]
    x += [m.Var(0, lb=0, ub=2147483647, integer=integer) for _ in range(12)]
    x += [m.Var(1, lb=1, integer=integer) for _ in range(6)]
    x += [m.Var(0, lb=0, integer=integer) for _ in range(8)]
    x += [m.Var(0, lb=0) for _ in range(12)]
    x += [m.Var(0, lb=-12000, ub=12000) for _ in range(2)]
    x += [m.Var(0) for _ in range(30)]
    x += [m.Var(0, lb=0, ub=2147483647, integer=integer) for _ in range(4)]
    x += [m.Var(1, lb=1, integer=integer) for _ in range(2)]
    x += [m.Var(0, lb=0, integer=integer) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=2147483647, integer=integer) for _ in range(6)]
    x += [m.Var(0, lb=0, integer=integer) for _ in range(12)]
    m.Equation(x[122] - 1.11111111111111*(x[6]*(2025*x[28] + 4420*x[34] + 7050*x[40]))/x[70] == -2100)
    m.Equation(x[123] - 1.11111111111111*(x[7]*(2025*x[29] + 4420*x[35] + 7050*x[41]))/x[71] == -2100)
    m.Equation(x[124] - 1.11111111111111*(x[8]*(2025*x[30] + 4420*x[36] + 7050*x[42]))/x[72] == -2100)
    m.Equation(x[125] - 1.11111111111111*(x[9]*(2025*x[31] + 4420*x[37] + 7050*x[43]))/x[73] == -2100)
    m.Equation(x[126] - 1.11111111111111*(x[10]*(2025*x[32] + 4420*x[38] + 7050*x[44]))/x[74] == -2100)
    m.Equation(x[127] - 1.11111111111111*(x[11]*(2025*x[33] + 4420*x[39] + 7050*x[45]))/x[75] == -2100)
    m.Equation(x[6] - (480*x[52] + 360*x[55])*(0.1*x[28] + 0.1*x[34] + 0.1*x[40] + 1)*(x[0] + 1) == 0)
    m.Equation(x[7] - (480*x[53] + 360*x[56])*(0.1*x[29] + 0.1*x[35] + 0.1*x[41] + 1)*(x[1] + 1) == 0)
    m.Equation(x[8] - (480*x[54] + 360*x[57])*(0.1*x[30] + 0.1*x[36] + 0.1*x[42] + 1)*(x[2] + 1) == 0)
    m.Equation(x[9] - (450*x[46] + 400*x[49])*(0.1*x[31] + 0.1*x[37] + 0.1*x[43] + 1)*(x[3] + 1) == 0)
    m.Equation(x[10] - (450*x[47] + 400*x[50])*(0.1*x[32] + 0.1*x[38] + 0.1*x[44] + 1)*(x[4] + 1) == 0)
    m.Equation(x[11] - (450*x[48] + 400*x[51])*(0.1*x[33] + 0.1*x[39] + 0.1*x[45] + 1)*(x[5] + 1) == 0)
    m.Equation(x[25] - x[123] - x[24]*x[70]/x[71] - (x[24]*x[76] + x[26]*x[80])/x[71]
        + (x[24]*x[76] + x[24]*x[78])/x[71] == 0)
    m.Equation(x[96] - x[124] - x[25]*x[71]/x[72] - (x[25]*x[77] + x[27]*x[81])/x[72]
        + (x[25]*x[77] + x[25]*x[79])/x[72] == 0)
    m.Equation(x[27] - x[126] - x[26]*x[73]/x[74] - (x[24]*x[78] + x[26]*x[82])/x[74]
        + (x[26]*x[80] + x[26]*x[82])/x[74] == 0)
    m.Equation(x[97] - x[127] - x[27]*x[74]/x[75] - (x[25]*x[79] + x[27]*x[83])/x[75]
        + (x[27]*x[81] + x[27]*x[83])/x[75] == 0)
    m.Equation(x[70] - 1.11111111111*(x[6]*x[28]) - 2.22222222222*(x[6]*x[34]) - 3.33333333333*(x[6]*x[40]) >= 0)
    m.Equation(x[71] - 1.11111111111*(x[7]*x[29]) - 2.22222222222*(x[7]*x[35]) - 3.33333333333*(x[7]*x[41]) >= 0)
    m.Equation(x[72] - 1.11111111111*(x[8]*x[30]) - 2.22222222222*(x[8]*x[36]) - 3.33333333333*(x[8]*x[42]) >= 0)
    m.Equation(x[73] - 1.11111111111*(x[9]*x[31]) - 2.22222222222*(x[9]*x[37]) - 3.33333333333*(x[9]*x[43]) >= 0)
    m.Equation(x[74] - 1.11111111111*(x[10]*x[32]) - 2.22222222222*(x[10]*x[38]) - 3.33333333333*(x[10]*x[44]) >= 0)
    m.Equation(x[75] - 1.11111111111*(x[11]*x[33]) - 2.22222222222*(x[11]*x[39]) - 3.33333333333*(x[11]*x[45]) >= 0)
    m.Equation(x[138] - (1950*x[28] + 4200*x[34] + 6600*x[40])/(4*x[52] + 7*x[55]) <= 0)
    m.Equation(x[139] - (1950*x[29] + 4200*x[35] + 6600*x[41])/(4*x[53] + 7*x[56]) <= 0)
    m.Equation(x[140] - (1950*x[30] + 4200*x[36] + 6600*x[42])/(4*x[54] + 7*x[57]) <= 0)
    m.Equation(x[141] - (1950*x[31] + 4200*x[37] + 6600*x[43])/(5*x[46] + 6*x[49]) <= 0)
    m.Equation(x[142] - (1950*x[32] + 4200*x[38] + 6600*x[44])/(5*x[47] + 6*x[50]) <= 0)
    m.Equation(x[143] - (1950*x[33] + 4200*x[39] + 6600*x[45])/(5*x[48] + 6*x[51]) <= 0)
    m.Equation((x[28] - x[29] + 2*x[34] - 2*x[35] + 3*x[40] - 3*x[41])**2*x[12]
        - 10000*(x[28] - x[29] + 2*x[34] - 2*x[35] + 3*x[40] - 3*x[41])**2 >= 0)
    m.Equation((x[29] - x[30] + 2*x[35] - 2*x[36] + 3*x[41] - 3*x[42])**2*x[13]
        - 10000*(x[29] - x[30] + 2*x[35] - 2*x[36] + 3*x[41] - 3*x[42])**2 >= 0)
    m.Equation((x[30] + 2*x[36] + 3*x[42])**2*x[14] - 10000*(x[30] + 2*x[36] + 3*x[42])**2 >= 0)
    m.Equation((x[31] - x[32] + 2*x[37] - 2*x[38] + 3*x[43] - 3*x[44])**2*x[15]
        - 10000*(x[31] - x[32] + 2*x[37] - 2*x[38] + 3*x[43] - 3*x[44])**2 >= 0)
    m.Equation((x[32] - x[33] + 2*x[38] - 2*x[39] + 3*x[44] - 3*x[45])**2*x[16]
        - 10000*(x[32] - x[33] + 2*x[38] - 2*x[39] + 3*x[44] - 3*x[45])**2 >= 0)
    m.Equation((x[33] + 2*x[39] + 3*x[45])**2*x[17] - 10000*(x[33] + 2*x[39] + 3*x[45])**2 >= 0)
    m.Equation((4*x[52] - 4*x[53] + 7*x[55] - 7*x[56])**2*x[18]
        - (4*x[52] - 4*x[53] + 7*x[55] - 7*x[56])**2*(1000*x[70] + 1000000) >= 0)
    m.Equation((4*x[53] - 4*x[54] + 7*x[56] - 7*x[57])**2*x[19]
        - (4*x[53] - 4*x[54] + 7*x[56] - 7*x[57])**2*(1000*x[71] + 1000000) >= 0)
    m.Equation((4*x[54] + 7*x[57])**2*x[20] - (4*x[54] + 7*x[57])**2*(1000*x[72] + 1000000) >= 0)
    m.Equation((5*x[46] - 5*x[47] + 6*x[49] - 6*x[50])**2*x[21]
        - (5*x[46] - 5*x[47] + 6*x[49] - 6*x[50])**2*(1000*x[73] + 1000000) >= 0)
    m.Equation((5*x[47] - 5*x[48] + 6*x[50] - 6*x[51])**2*x[22]
        - (5*x[47] - 5*x[48] + 6*x[50] - 6*x[51])**2*(1000*x[74] + 1000000) >= 0)
    m.Equation((5*x[48] + 6*x[51])**2*x[23] - (5*x[48] + 6*x[51])**2*(1000*x[75] + 1000000) >= 0)
    m.Equation(x[98] - 315*(x[64]*x[34]) - 2100*x[64] - 420*(x[64]*x[40]) - 315*(x[67]*x[37]) - 2100*x[67]
        - 420*(x[67]*x[43]) - 210*(x[58]*x[34]) - 1400*x[58] - 280*(x[58]*x[40]) - 210*(x[61]*x[37])
        - 1400*x[61] - 280*(x[61]*x[43]) == 0)
    m.Equation(x[99] - 315*(x[65]*x[35]) - 2100*x[65] - 420*(x[65]*x[41]) - 315*(x[68]*x[38]) - 2100*x[68]
        - 420*(x[68]*x[44]) - 210*(x[59]*x[35]) - 1400*x[59] - 280*(x[59]*x[41]) - 210*(x[62]*x[38])
        - 1400*x[62] - 280*(x[62]*x[44]) == 0)
    m.Equation(x[100] - 315*(x[66]*x[36]) - 2100*x[66] - 420*(x[66]*x[42]) - 315*(x[69]*x[39]) - 2100*x[69]
        - 420*(x[69]*x[45]) - 210*(x[60]*x[36]) - 1400*x[60] - 280*(x[60]*x[42]) - 210*(x[63]*x[39])
        - 1400*x[63] - 280*(x[63]*x[45]) == 0)
    m.Equation(x[29] + x[35] + x[41] == 1)
    m.Equation(x[30] + x[36] + x[42] == 1)
    m.Equation(x[31] + x[37] + x[43] == 1)
    m.Equation(x[32] + x[38] + x[44] == 1)
    m.Equation(x[33] + x[39] + x[45] == 1)
    m.Equation(x[52] + x[55] == 1)
    m.Equation(x[53] + x[56] == 1)
    m.Equation(x[54] + x[57] == 1)
    m.Equation(x[46] + x[49] == 1)
    m.Equation(x[47] + x[50] == 1)
    m.Equation(x[48] + x[51] == 1)
    m.Equation(x[24] - x[122] == 0)
    m.Equation(x[26] - x[125] == 0)
    m.Equation(x[128] == 1100)
    m.Equation(x[58] - x[128] + x[135] - x[136] - x[144] == 0)
    m.Equation(x[59] - x[58] + x[78] - x[80] - x[145] == 0)
    m.Equation(x[60] - x[59] + x[79] - x[81] - x[146] == 0)
    m.Equation(x[129] == 2200)
    m.Equation(x[61] - x[129] - x[135] + x[136] - x[147] == 0)
    m.Equation(x[62] - x[61] - x[78] + x[80] - x[148] == 0)
    m.Equation(x[63] - x[62] - x[79] + x[81] - x[149] == 0)
    m.Equation(x[130] == 150)
    m.Equation(x[64] - x[130] - x[150] == 0)
    m.Equation(x[65] - x[64] - x[151] == 0)
    m.Equation(x[66] - x[65] - x[152] == 0)
    m.Equation(x[131] == 100)
    m.Equation(x[67] - x[131] - x[153] == 0)
    m.Equation(x[68] - x[67] - x[154] == 0)
    m.Equation(x[69] - x[68] - x[155] == 0)
    m.Equation(x[132] - x[128] - x[130] == 0)
    m.Equation(x[70] - x[58] - x[64] == 0)
    m.Equation(x[71] - x[59] - x[65] == 0)
    m.Equation(x[72] - x[60] - x[66] == 0)
    m.Equation(x[133] - x[129] - x[131] == 0)
    m.Equation(x[73] - x[61] - x[67] == 0)
    m.Equation(x[74] - x[62] - x[68] == 0)
    m.Equation(x[75] - x[63] - x[69] == 0)
    m.Equation(x[144] >= 0)
    m.Equation(x[145] >= 0)
    m.Equation(x[146] >= 0)
    m.Equation(x[147] >= 0)
    m.Equation(x[148] >= 0)
    m.Equation(x[149] >= 0)
    m.Equation(x[90] - x[144] >= 0)
    m.Equation(x[91] - x[145] >= 0)
    m.Equation(x[92] - x[146] >= 0)
    m.Equation(x[93] - x[147] >= 0)
    m.Equation(x[94] - x[148] >= 0)
    m.Equation(x[95] - x[149] >= 0)
    m.Equation(x[84] - x[150] >= 0)
    m.Equation(x[85] - x[151] >= 0)
    m.Equation(x[86] - x[152] >= 0)
    m.Equation(x[87] - x[153] >= 0)
    m.Equation(x[88] - x[154] >= 0)
    m.Equation(x[89] - x[155] >= 0)
    m.Equation(-x[84] - x[87] - x[90] - x[93] >= -100)
    m.Equation(-x[85] - x[88] - x[91] - x[94] >= -100)
    m.Equation(-x[86] - x[89] - x[92] - x[95] >= -100)
    m.Equation(x[64] - 0.2*x[70] <= 0)
    m.Equation(x[65] - 0.2*x[71] <= 0)
    m.Equation(x[66] - 0.2*x[72] <= 0)
    m.Equation(x[67] - 0.2*x[73] <= 0)
    m.Equation(x[68] - 0.2*x[74] <= 0)
    m.Equation(x[69] - 0.2*x[75] <= 0)
    m.Equation(x[134] == 0)
    m.Equation(x[76] == 0)
    m.Equation(x[77] == 0)
    m.Equation(x[137] == 0)
    m.Equation(x[82] == 0)
    m.Equation(x[83] == 0)
    m.Equation(x[138] + x[141] <= 2739)
    m.Equation(x[139] + x[142] <= 2739)
    m.Equation(x[140] + x[143] <= 2607)
    m.Equation(x[138] + x[141] >= 2241)
    m.Equation(x[139] + x[142] >= 2241)
    m.Equation(x[140] + x[143] >= 2133)
    m.Equation(x[138] + x[139] + x[140] + x[141] + x[142] + x[143] >= 7350)
    m.Equation(x[116] == 0)
    m.Equation(x[117] == 0)
    m.Equation(x[118] == 0)
    m.Equation(x[119] == 0)
    m.Equation(x[120] == 0)
    m.Equation(x[121] == 0)
    m.Equation(x[110] == 0)
    m.Equation(x[111] == 0)
    m.Equation(x[112] == 0)
    m.Equation(x[113] == 0)
    m.Equation(x[114] == 0)
    m.Equation(x[115] == 0)
    m.Equation(x[104] - 1000*x[134] - 1000*x[136] == 0)
    m.Equation(x[105] - 1000*x[76] - 1000*x[80] == 0)
    m.Equation(x[106] - 1000*x[77] - 1000*x[81] == 0)
    m.Equation(x[107] - 1000*x[135] - 1000*x[137] == 0)
    m.Equation(x[108] - 1000*x[78] - 1000*x[82] == 0)
    m.Equation(x[109] - 1000*x[79] - 1000*x[83] == 0)
    m.Equation(x[101] - x[12] - x[15] - x[18] - x[21] - x[104] - x[107] - x[110] - x[113] - x[116] - x[119] == 0)
    m.Equation(x[102] - x[13] - x[16] - x[19] - x[22] - x[105] - x[108] - x[111] - x[114] - x[117] - x[120] == 0)
    m.Equation(x[103] - x[14] - x[17] - x[20] - x[23] - x[106] - x[109] - x[112] - x[115] - x[118] - x[121] == 0)
    m.Equation(x[28] + x[34] + x[40] == 1)
    m.Minimize(0.0009231163463866*x[98] + 0.0008521437889662*x[99] + 0.0007866278610666*x[100]
        + 0.0009231163463866*x[101] + 0.0008521437889662*x[102] + 0.0007866278610666*x[103])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
