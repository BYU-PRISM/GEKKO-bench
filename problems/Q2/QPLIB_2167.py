"""QPLIB_2167

Set:          Q2, QPLIB
Application:  quadratic program submitted to QPLIB; application not documented by the source
Type:         MINLP, minimize
Solver size:  253 variables (61 integer), 183 equations, 61 slacks
Model:        192 variables, 183 constraints (122 equalities), 862 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    6.0, best known (QPLIB qplib.solu)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       QPLIB_2167.qplib
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(61)]
    x += [m.Var(0) for _ in range(8)]
    x += [m.Var(0, lb=0) for _ in range(11)]
    x.append(m.Var(0))
    x += [m.Var(0, lb=0) for _ in range(50)]
    x += [m.Var(0) for _ in range(61)]
    m.Equation(x[68] - 71*x[61] - 0.26*x[62] - 9*x[63] - 4.6*x[64] - 14*x[65] - x[66] - x[67] - x[69] <= -1)
    m.Equation(x[68] - 72*x[61] - 0.38*x[62] - 6*x[63] - 4.1*x[64] - 14*x[65] - 1.7*x[66] - 0.588*x[67] - x[70] <= -1)
    m.Equation(x[68] - 55*x[61] - 0.26*x[62] - 4*x[63] - 3.42*x[64] - 14*x[65] - x[66] - x[67] - x[71] <= -1)
    m.Equation(x[68] - 60*x[61] - 0.253*x[62] - 12.062*x[63] - 4.603*x[64] - 16*x[65] - 1.45*x[66] - 0.788*x[67]
        - x[72] <= -1)
    m.Equation(57*x[61] + 0.16*x[62] + 22*x[63] + 5.75*x[64] + 18*x[65] + 2.25*x[66] + 0.571*x[67] - x[68] - x[73] <= -1)
    m.Equation(x[68] - 68*x[61] - 0.26*x[62] - 5*x[63] - 4.31*x[64] - 12*x[65] - x[66] - 0.857*x[67] - x[74] <= -1)
    m.Equation(x[68] - 62*x[61] - 0.23*x[62] - 31*x[63] - 5.43*x[64] - 22.5*x[65] - 1.875*x[66] - 0.857*x[67] - x[75] <= -1)
    m.Equation(x[68] - 60*x[61] - 0.33*x[62] - 8*x[63] - 5.25*x[64] - 14*x[65] - x[66] - x[67] - x[76] <= -1)
    m.Equation(x[68] - 46*x[61] - 0.34*x[62] - 5.09*x[64] - 16*x[65] - 1.14*x[66] - 1.003*x[67] - x[77] <= -1)
    m.Equation(x[68] - 54*x[61] - 0.14*x[62] - 13*x[63] - 4.49*x[64] - 15.5*x[65] - 1.19*x[66] - 0.93*x[67] - x[78] <= -1)
    m.Equation(77*x[61] + 0.13*x[62] + 16*x[63] + 4.23*x[64] + 18*x[65] + 1.8*x[66] + 0.714*x[67] - x[68] - x[79] <= -1)
    m.Equation(x[68] - 62*x[61] - 0.45*x[62] - 9*x[63] - 3.6*x[64] - 16*x[65] - 1.14*x[66] - 1.003*x[67] - x[80]
        - x[81] <= -1)
    m.Equation(x[68] - 73*x[61] - 0.33*x[62] - 6*x[63] - 4*x[64] - 14*x[65] - x[66] - x[67] - x[82] <= -1)
    m.Equation(x[68] - 60*x[61] - 0.15*x[62] - 10*x[63] - 3.73*x[64] - 14*x[65] - x[66] - x[67] - x[83] <= -1)
    m.Equation(62*x[61] + 0.12*x[62] + 23*x[63] + 5.8*x[64] + 11.67*x[65] + 2.33*x[66] + 0.358*x[67] - x[68] - x[84] <= -1)
    m.Equation(x[68] - 55*x[61] - 0.25*x[62] - 12.063*x[63] - 4.29*x[64] - 14*x[65] - x[66] - x[67] - x[80] - x[85] <= -1)
    m.Equation(69*x[61] + 0.26*x[62] + 11*x[63] + 4.65*x[64] + 18*x[65] + 1.64*x[66] + 0.784*x[67] - x[68] + x[80]
        - x[86] <= -1)
    m.Equation(62.529*x[61] + 0.07*x[62] + 20*x[63] + 5.2*x[64] + 24*x[65] + 2*x[66] + 0.857*x[67] - x[68] + x[80]
        - x[87] <= -1)
    m.Equation(66*x[61] + 0.09*x[62] + 17*x[63] + 5.819*x[64] + 8*x[65] + 1.333*x[66] + 0.429*x[67] - x[68] - x[88] <= -1)
    m.Equation(66*x[61] + 0.22*x[62] + 15*x[63] + 5.4*x[64] + 27*x[65] + 2.25*x[66] + 0.857*x[67] - x[68] + x[80]
        - x[89] <= -1)
    m.Equation(69*x[61] + 0.15*x[62] + 12*x[63] + 5.39*x[64] + 19.5*x[65] + 1.625*x[66] + 0.857*x[67] - x[68] - x[90] <= -1)
    m.Equation(85*x[61] + 0.18*x[62] + 19*x[63] + 5.46*x[64] + 13.83*x[65] + 1.38*x[66] + 0.71*x[67] - x[68] + x[80]
        - x[91] <= -1)
    m.Equation(73*x[61] + 0.23*x[62] + 12.733*x[63] + 6.06*x[64] + 7.5*x[65] + 1.5*x[66] + 0.36*x[67] - x[68] - x[92] <= -1)
    m.Equation(71*x[61] + 0.17*x[62] + 4.65*x[64] + 8*x[65] + x[66] + 0.57*x[67] - x[68] - x[93] <= -1)
    m.Equation(x[68] - 55*x[61] - 0.21*x[62] - 4.2*x[63] - 4.16*x[64] - 14*x[65] - 1.56*x[66] - 0.64*x[67] - x[80]
        - x[94] <= -1)
    m.Equation(x[68] - 61*x[61] - 0.61*x[62] - 13.1*x[63] - 4.07*x[64] - 13*x[65] - 1.625*x[66] - 0.571*x[67] - x[95] <= -1)
    m.Equation(x[68] - 54*x[61] - 0.35*x[62] - 9.3*x[63] - 3.63*x[64] - 11*x[65] - 1.222*x[66] - 0.64*x[67] - x[96] <= -1)
    m.Equation(x[68] - 70*x[61] - 0.27*x[62] - 4.7*x[63] - 4.49*x[64] - 22*x[65] - 2*x[66] - 0.786*x[67] - x[80]
        - x[97] <= -1)
    m.Equation(x[68] - 79*x[61] - 0.15*x[62] - 17.5*x[63] - 4.27*x[64] - 13*x[65] - 1.3*x[66] - 0.714*x[67] - x[98] <= -1)
    m.Equation(59*x[61] + 0.03*x[62] + 21.3*x[63] + 6.29*x[64] + 17*x[65] + 1.31*x[66] + 0.928*x[67] - x[68] - x[99] <= -1)
    m.Equation(x[68] - 58*x[61] - 0.3*x[62] - 9.4*x[63] - 3.49*x[64] - 14*x[65] - x[66] - x[67] - x[100] <= -1)
    m.Equation(60*x[61] + 0.01*x[62] + 24.6*x[63] + 5.65*x[64] + 39*x[65] + 3*x[66] + 0.928*x[67] - x[68] - x[101] <= -1)
    m.Equation(x[68] - 66*x[61] - 0.29*x[62] - 15.6*x[63] - 6.15*x[64] - 14*x[65] - x[66] - x[67] - x[102] <= -1)
    m.Equation(x[68] - 63*x[61] - 0.15*x[62] - 13*x[63] - 4.57*x[64] - 13*x[65] - 1.08*x[66] - 0.857*x[67] - x[103] <= -1)
    m.Equation(x[68] - 57*x[61] - 0.13*x[62] - 18.6*x[63] - 4.37*x[64] - 12.33*x[65] - 1.37*x[66] - 0.642*x[67]
        - x[104] <= -1)
    m.Equation(x[68] - 70*x[61] - 0.1*x[62] - 9.8*x[63] - 5.3*x[64] - 23*x[65] - 2.3*x[66] - 0.714*x[67] - x[105] <= -1)
    m.Equation(x[68] - 79*x[61] - 0.17*x[62] - 11.9*x[63] - 5.15*x[64] - 10.5*x[65] - 1.05*x[66] - 0.714*x[67]
        - x[106] <= -1)
    m.Equation(x[68] - 72*x[61] - 0.187*x[62] - 12*x[63] - 5.02*x[64] - 13*x[65] - 1.18*x[66] - 0.785*x[67] - x[107] <= -1)
    m.Equation(x[68] - 51*x[61] - 0.16*x[62] - 13.2*x[63] - 5.26*x[64] - 11*x[65] - x[66] - 0.786*x[67] - x[108] <= -1)
    m.Equation(x[68] - 70*x[61] - 0.25*x[62] - 9.7*x[63] - 5.57*x[64] - 5.5*x[65] - 1.1*x[66] - 0.357*x[67] - x[80]
        - x[109] <= -1)
    m.Equation(x[68] - 65*x[61] - 0.36*x[62] - 8.8*x[63] - 5.78*x[64] - 12*x[65] - x[66] - 0.857*x[67] - x[110] <= -1)
    m.Equation(x[68] - 78*x[61] - 0.06*x[62] - 16.1*x[63] - 5.62*x[64] - 13.67*x[65] - 1.367*x[66] - 0.714*x[67]
        - x[111] <= -1)
    m.Equation(86*x[61] + 0.225*x[62] + 12.2*x[63] + 5.2*x[64] + 24*x[65] + 2.18*x[66] + 0.786*x[67] - x[68] - x[112] <= -1)
    m.Equation(x[68] - 56*x[61] - 0.25*x[62] - 11*x[63] - 4.72*x[64] - 11*x[65] - x[66] - 0.785*x[67] - x[113] <= -1)
    m.Equation(x[68] - 60*x[61] - 0.12*x[62] - 10.2*x[63] - 4.31*x[64] - 15*x[65] - 1.67*x[66] - 0.64*x[67] - x[114] <= -1)
    m.Equation(x[68] - 59*x[61] - 0.29*x[62] - 7.5*x[63] - 4.75*x[64] - 13*x[65] - 1.08*x[66] - 0.857*x[67] - x[115] <= -1)
    m.Equation(x[68] - 54*x[61] - 0.217*x[62] - 17.9*x[63] - 4.54*x[64] - 16.5*x[65] - 1.18*x[66] - x[67] - x[116] <= -1)
    m.Equation(x[68] - 64*x[61] - 0.2*x[62] - 7.1*x[63] - 4.58*x[64] - 14*x[65] - x[66] - x[67] - x[117] <= -1)
    m.Equation(x[68] - 54*x[61] - 0.07*x[62] - 16.8*x[63] - 4.16*x[64] - 18*x[65] - 1.5*x[66] - 0.857*x[67] - x[80]
        - x[118] <= -1)
    m.Equation(78*x[61] + 0.05*x[62] + 10*x[63] + 4.44*x[64] + 15*x[65] + 1.36*x[66] + 0.786*x[67] - x[68] - x[119] <= -1)
    m.Equation(x[68] - 55*x[61] - 0.28*x[62] - 5.5*x[63] - 4.48*x[64] - 22*x[65] - 1.83*x[66] - 0.857*x[67] - x[120] <= -1)
    m.Equation(x[68] - 59*x[61] - 0.344*x[62] - 9.1*x[63] - 4.04*x[64] - 9*x[65] - x[66] - 0.643*x[67] - x[121] <= -1)
    m.Equation(74*x[61] + 0.2*x[62] + 4.8*x[63] + 4.56*x[64] + 12.5*x[65] + 1.04*x[66] + 0.857*x[67] - x[68] - x[122] <= -1)
    m.Equation(65*x[61] + 0.16*x[62] + 8.5*x[63] + 5.47*x[64] + 16*x[65] + 1.45*x[66] + 0.786*x[67] - x[68] + x[80]
        - x[123] <= -1)
    m.Equation(58*x[61] + 0.17*x[62] + 28.9*x[63] + 6.73*x[64] + 26.08*x[65] + 2.01*x[66] + 0.928*x[67] - x[68]
        - x[124] <= -1)
    m.Equation(x[68] - 70*x[61] - 0.38*x[62] - 4.55*x[64] - 10*x[65] - x[66] - 0.714*x[67] - x[125] <= -1)
    m.Equation(63*x[61] + 0.3*x[62] + 6.9*x[63] + 3.52*x[64] + 18.16*x[65] + 1.51*x[66] + 0.857*x[67] - x[68] - x[126] <= -1)
    m.Equation(x[68] - 59*x[61] - 0.17*x[62] - 14.3*x[63] - 5.49*x[64] - 13.5*x[65] - 1.5*x[66] - 0.643*x[67] - x[127] <= -1)
    m.Equation(x[68] - 57*x[61] - 0.228*x[62] - 9.7*x[63] - 4.29*x[64] - 11*x[65] - x[66] - 0.786*x[67] - x[128] <= -1)
    m.Equation(78*x[61] + 0.23*x[62] + 40*x[63] + 6.23*x[64] + 14*x[65] + 1.4*x[66] + 0.714*x[67] - x[68] - x[129] <= -1)
    m.Equation(62*x[61] + 0.26*x[62] + 7.6*x[63] + 4.42*x[64] + 14*x[65] + x[66] + x[67] - x[68] - x[130] <= -1)
    m.Equation(-x[0] - x[131] == -1)
    m.Equation(-x[1] - x[132] == -1)
    m.Equation(-x[2] - x[133] == -1)
    m.Equation(-x[3] - x[134] == -1)
    m.Equation(-x[4] - x[135] == -1)
    m.Equation(-x[5] - x[136] == -1)
    m.Equation(-x[6] - x[137] == -1)
    m.Equation(-x[7] - x[138] == -1)
    m.Equation(-x[8] - x[139] == -1)
    m.Equation(-x[9] - x[140] == -1)
    m.Equation(-x[10] - x[141] == -1)
    m.Equation(-x[11] - x[142] == -1)
    m.Equation(-x[12] - x[143] == -1)
    m.Equation(-x[13] - x[144] == -1)
    m.Equation(-x[14] - x[145] == -1)
    m.Equation(-x[15] - x[146] == -1)
    m.Equation(-x[16] - x[147] == -1)
    m.Equation(-x[17] - x[148] == -1)
    m.Equation(-x[18] - x[149] == -1)
    m.Equation(-x[19] - x[150] == -1)
    m.Equation(-x[20] - x[151] == -1)
    m.Equation(-x[21] - x[152] == -1)
    m.Equation(-x[22] - x[153] == -1)
    m.Equation(-x[23] - x[154] == -1)
    m.Equation(-x[24] - x[155] == -1)
    m.Equation(-x[25] - x[156] == -1)
    m.Equation(-x[26] - x[157] == -1)
    m.Equation(-x[27] - x[158] == -1)
    m.Equation(-x[28] - x[159] == -1)
    m.Equation(-x[29] - x[160] == -1)
    m.Equation(-x[30] - x[161] == -1)
    m.Equation(-x[31] - x[162] == -1)
    m.Equation(-x[32] - x[163] == -1)
    m.Equation(-x[33] - x[164] == -1)
    m.Equation(-x[34] - x[165] == -1)
    m.Equation(-x[35] - x[166] == -1)
    m.Equation(-x[36] - x[167] == -1)
    m.Equation(-x[37] - x[168] == -1)
    m.Equation(-x[38] - x[169] == -1)
    m.Equation(-x[39] - x[170] == -1)
    m.Equation(-x[40] - x[171] == -1)
    m.Equation(-x[41] - x[172] == -1)
    m.Equation(-x[42] - x[173] == -1)
    m.Equation(-x[43] - x[174] == -1)
    m.Equation(-x[44] - x[175] == -1)
    m.Equation(-x[45] - x[176] == -1)
    m.Equation(-x[46] - x[177] == -1)
    m.Equation(-x[47] - x[178] == -1)
    m.Equation(-x[48] - x[179] == -1)
    m.Equation(-x[49] - x[180] == -1)
    m.Equation(-x[50] - x[181] == -1)
    m.Equation(-x[51] - x[182] == -1)
    m.Equation(-x[52] - x[183] == -1)
    m.Equation(-x[53] - x[184] == -1)
    m.Equation(-x[54] - x[185] == -1)
    m.Equation(-x[55] - x[186] == -1)
    m.Equation(-x[56] - x[187] == -1)
    m.Equation(-x[57] - x[188] == -1)
    m.Equation(-x[58] - x[189] == -1)
    m.Equation(-x[59] - x[190] == -1)
    m.Equation(-x[60] - x[191] == -1)
    m.Equation(x[69]*x[131] == 0)
    m.Equation(x[70]*x[132] == 0)
    m.Equation(x[71]*x[133] == 0)
    m.Equation(x[72]*x[134] == 0)
    m.Equation(x[73]*x[135] == 0)
    m.Equation(x[74]*x[136] == 0)
    m.Equation(x[75]*x[137] == 0)
    m.Equation(x[76]*x[138] == 0)
    m.Equation(x[77]*x[139] == 0)
    m.Equation(x[78]*x[140] == 0)
    m.Equation(x[79]*x[141] == 0)
    m.Equation(x[81]*x[142] == 0)
    m.Equation(x[82]*x[143] == 0)
    m.Equation(x[83]*x[144] == 0)
    m.Equation(x[84]*x[145] == 0)
    m.Equation(x[85]*x[146] == 0)
    m.Equation(x[86]*x[147] == 0)
    m.Equation(x[87]*x[148] == 0)
    m.Equation(x[88]*x[149] == 0)
    m.Equation(x[89]*x[150] == 0)
    m.Equation(x[90]*x[151] == 0)
    m.Equation(x[91]*x[152] == 0)
    m.Equation(x[92]*x[153] == 0)
    m.Equation(x[93]*x[154] == 0)
    m.Equation(x[94]*x[155] == 0)
    m.Equation(x[95]*x[156] == 0)
    m.Equation(x[96]*x[157] == 0)
    m.Equation(x[97]*x[158] == 0)
    m.Equation(x[98]*x[159] == 0)
    m.Equation(x[99]*x[160] == 0)
    m.Equation(x[100]*x[161] == 0)
    m.Equation(x[101]*x[162] == 0)
    m.Equation(x[102]*x[163] == 0)
    m.Equation(x[103]*x[164] == 0)
    m.Equation(x[104]*x[165] == 0)
    m.Equation(x[105]*x[166] == 0)
    m.Equation(x[106]*x[167] == 0)
    m.Equation(x[107]*x[168] == 0)
    m.Equation(x[108]*x[169] == 0)
    m.Equation(x[109]*x[170] == 0)
    m.Equation(x[110]*x[171] == 0)
    m.Equation(x[111]*x[172] == 0)
    m.Equation(x[112]*x[173] == 0)
    m.Equation(x[113]*x[174] == 0)
    m.Equation(x[114]*x[175] == 0)
    m.Equation(x[115]*x[176] == 0)
    m.Equation(x[116]*x[177] == 0)
    m.Equation(x[117]*x[178] == 0)
    m.Equation(x[118]*x[179] == 0)
    m.Equation(x[119]*x[180] == 0)
    m.Equation(x[120]*x[181] == 0)
    m.Equation(x[121]*x[182] == 0)
    m.Equation(x[122]*x[183] == 0)
    m.Equation(x[123]*x[184] == 0)
    m.Equation(x[124]*x[185] == 0)
    m.Equation(x[125]*x[186] == 0)
    m.Equation(x[126]*x[187] == 0)
    m.Equation(x[127]*x[188] == 0)
    m.Equation(x[128]*x[189] == 0)
    m.Equation(x[129]*x[190] == 0)
    m.Equation(x[130]*x[191] == 0)
    m.Minimize(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13]
        + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25]
        + x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32] + x[33] + x[34] + x[35] + x[36] + x[37]
        + x[38] + x[39] + x[40] + x[41] + x[42] + x[43] + x[44] + x[45] + x[46] + x[47] + x[48] + x[49]
        + x[50] + x[51] + x[52] + x[53] + x[54] + x[55] + x[56] + x[57] + x[58] + x[59] + x[60])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
