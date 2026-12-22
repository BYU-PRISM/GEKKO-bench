"""waterno2_01

Set:          X2, MINLPLib
Application:  Water Network Operation
Type:         MINLP, minimize
Solver size:  246 variables (9 integer), 204 equations, 84 slacks
Model:        162 variables, 204 constraints (120 equalities), 440 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; nonlinear constraints; fixed variables
Reference:    19.45668046, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       waterno2_01.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x0 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.6, 0.8, 0.85, 0.7, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.36, 0.216, 0.64, 
        0.512, 0.7225, 0.614125, 0.49, 0.343, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3.5, 2, 4.1, 2.5, 4, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 62, 
        92.5, 105, 0, 0, 0, 0, 0, 0, 0, 49, 0, 0, 0, 0.2, 0.2, 0.2, 0.25, 0.25, 0.4, 0.4, 0.24, 0.24, 100, 0, 
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    lb = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.6, 0.8, 0.85, 0.7, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.36, 0.216, 0.64, 
        0.512, 0.7225, 0.614125, 0.49, 0.343, 0, 0, 0, 0, 0, 0, 0, 0, 0, None, -1000, None, None, None, -1000, 
        None, None, -1000, None, None, None, -1000, None, None, -1000, None, None, None, -1000, None, None, 0, 
        0, 0, 0, 0, 0, 3.5, 2, 4.1, 2.5, 4, 2, -1000, None, None, None, -1000, None, None, -1000, None, 62, 92.5, 
        105, 0, -125, 0, 0, -100, 0, -125, 49, -49, -65, -95, 0.2, 0.2, 0.2, 0.25, 0.25, 0.4, 0.4, 0.24, 0.24, 
        100, 0, None, None, None, None, 0, None, None, None, None, 0, None, None, None, None, 0, None, None, 
        None, None, 0, None, None, None, None, 0, None, None, None, None, 0, None, None, None, None, 0, None, 
        None, None, None, 0, None, None, None, None, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    ub = [5, 5, 5, 0.8, 0.8, 0.8, 0.5, 0.5, 0.7, 0.7, 0.58, 0.58, 1, 1, 1, 1, 0.64, 0.64, 0.64, 0.25, 0.25, 0.49, 
        0.49, 0.3364, 0.3364, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, None, 1000, None, None, None, 
        1000, None, None, 1000, None, None, None, 1000, None, None, 1000, None, None, None, 1000, None, None, 
        5, 2.4, 2.4, 5, 1.16, 5, 3.5, 5, 4.1, 5, 4, 6, 1000, None, None, None, 1000, None, None, 1000, None, 
        65, 95, 109, 1000, 125, 1000, 1000, 100, 1000, 125, 49, 1000, 1000, 1000, 0.8, 0.8, 0.8, 0.5, 0.5, 0.7, 
        0.7, 0.58, 0.58, 1000, 54.1717996137183, None, None, None, None, 54.1717996137183, None, None, None, 
        None, 54.1717996137183, None, None, None, None, 93.045051789432, None, None, None, None, 93.045051789432, 
        None, None, None, None, 112.384987749469, None, None, None, None, 112.384987749469, None, None, None, 
        None, 42.066542469172, None, None, None, None, 42.066542469172, None, None, None, None, 25, 25, 25, 0.512, 
        0.512, 0.512, 0.125, 0.125, 0.343, 0.343, 0.195112, 0.195112]
    ints = {33, 34, 35, 36, 37, 38, 39, 40, 41}
    x = [m.Param(lb[i]) if lb[i] is not None and lb[i] == ub[i]
         else m.Var(x0[i], lb=lb[i], ub=ub[i], integer=integer and i in ints) for i in range(166)]
    m.Equation(x[0]**2 - x[154] == 0)
    m.Equation(x[1]**2 - x[155] == 0)
    m.Equation(x[2]**2 - x[156] == 0)
    m.Equation(x[3]**2 - x[16] == 0)
    m.Equation(x[3]**3 - x[157] == 0)
    m.Equation(x[4]**2 - x[17] == 0)
    m.Equation(x[4]**3 - x[158] == 0)
    m.Equation(x[5]**2 - x[18] == 0)
    m.Equation(x[5]**3 - x[159] == 0)
    m.Equation(x[6]**2 - x[19] == 0)
    m.Equation(x[6]**3 - x[160] == 0)
    m.Equation(x[7]**2 - x[20] == 0)
    m.Equation(x[7]**3 - x[161] == 0)
    m.Equation(x[8]**2 - x[21] == 0)
    m.Equation(x[8]**3 - x[162] == 0)
    m.Equation(x[9]**2 - x[22] == 0)
    m.Equation(x[9]**3 - x[163] == 0)
    m.Equation(x[10]**2 - x[23] == 0)
    m.Equation(x[10]**3 - x[164] == 0)
    m.Equation(x[11]**2 - x[24] == 0)
    m.Equation(x[11]**3 - x[165] == 0)
    m.Equation(x[3]*x[12] - x[78] == 0)
    m.Equation(x[12]*x[16] - x[112] == 0)
    m.Equation(x[4]*x[12] - x[82] == 0)
    m.Equation(x[12]*x[17] - x[117] == 0)
    m.Equation(x[5]*x[12] - x[42] == 0)
    m.Equation(x[12]*x[18] - x[122] == 0)
    m.Equation(x[12]**2 - x[25] == 0)
    m.Equation(x[3]*x[25] - x[111] == 0)
    m.Equation(x[4]*x[25] - x[116] == 0)
    m.Equation(x[5]*x[25] - x[121] == 0)
    m.Equation(x[12]**3 - x[26] == 0)
    m.Equation(x[33]*x[26] - x[110] == 0)
    m.Equation(x[34]*x[26] - x[115] == 0)
    m.Equation(x[35]*x[26] - x[120] == 0)
    m.Equation(x[6]*x[13] - x[45] == 0)
    m.Equation(x[13]*x[19] - x[127] == 0)
    m.Equation(x[7]*x[13] - x[49] == 0)
    m.Equation(x[13]*x[20] - x[132] == 0)
    m.Equation(x[13]**2 - x[27] == 0)
    m.Equation(x[6]*x[27] - x[126] == 0)
    m.Equation(x[7]*x[27] - x[131] == 0)
    m.Equation(x[13]**3 - x[28] == 0)
    m.Equation(x[36]*x[28] - x[125] == 0)
    m.Equation(x[37]*x[28] - x[130] == 0)
    m.Equation(x[8]*x[14] - x[52] == 0)
    m.Equation(x[14]*x[21] - x[137] == 0)
    m.Equation(x[9]*x[14] - x[56] == 0)
    m.Equation(x[14]*x[22] - x[142] == 0)
    m.Equation(x[14]**2 - x[29] == 0)
    m.Equation(x[8]*x[29] - x[136] == 0)
    m.Equation(x[9]*x[29] - x[141] == 0)
    m.Equation(x[14]**3 - x[30] == 0)
    m.Equation(x[38]*x[30] - x[135] == 0)
    m.Equation(x[39]*x[30] - x[140] == 0)
    m.Equation(x[10]*x[15] - x[59] == 0)
    m.Equation(x[15]*x[23] - x[147] == 0)
    m.Equation(x[11]*x[15] - x[63] == 0)
    m.Equation(x[15]*x[24] - x[152] == 0)
    m.Equation(x[15]**2 - x[31] == 0)
    m.Equation(x[10]*x[31] - x[146] == 0)
    m.Equation(x[11]*x[31] - x[151] == 0)
    m.Equation(x[15]**3 - x[32] == 0)
    m.Equation(x[40]*x[32] - x[145] == 0)
    m.Equation(x[41]*x[32] - x[150] == 0)
    m.Equation(x[76] + 27.42831624*x[77] + 37.5407324*x[78] - 57.2814121*x[79] == 0)
    m.Equation(x[80] - 57.2814121*x[79] + 27.42831624*x[81] + 37.5407324*x[82] == 0)
    m.Equation(37.5407324*x[42] - 57.2814121*x[79] + x[83] + 27.42831624*x[84] == 0)
    m.Equation(x[43] + 50.37356589*x[44] + 43.14087708*x[45] - 76.45219958*x[46] == 0)
    m.Equation(x[47] - 76.45219958*x[46] + 50.37356589*x[48] + 43.14087708*x[49] == 0)
    m.Equation(x[50] - 25.39911174*x[51] + 58.31011875*x[52] - 69.39622571*x[53] == 0)
    m.Equation(x[54] - 69.39622571*x[53] - 25.39911174*x[55] + 58.31011875*x[56] == 0)
    m.Equation(x[57] + 63.61644904*x[58] - 2.03724124*x[59] - 34.92732674*x[60] == 0)
    m.Equation(x[61] - 34.92732674*x[60] + 63.61644904*x[62] - 2.03724124*x[63] == 0)
    m.Equation(x[64] >= 0.296666667)
    m.Equation(x[65] - x[0] == 0)
    m.Equation(x[66] - x[1] == 0)
    m.Equation(x[1] - x[67] == 0)
    m.Equation(x[68] - x[2] == 0)
    m.Equation(x[69] == 0.296666667)
    m.Equation(x[64] - x[65] == 0)
    m.Equation(3600*x[0] - 3600*x[66] + 1800*x[70] - 1800*x[71] == 0)
    m.Equation(3600*x[67] - 3600*x[68] + 720*x[72] - 720*x[73] == 0)
    m.Equation(3600*x[2] - 3600*x[69] + 1600*x[74] - 1600*x[75] == 0)
    m.Equation(x[3] - 0.2*x[33] >= 0)
    m.Equation(x[4] - 0.2*x[34] >= 0)
    m.Equation(x[5] - 0.2*x[35] >= 0)
    m.Equation(x[6] - 0.25*x[36] >= 0)
    m.Equation(x[7] - 0.25*x[37] >= 0)
    m.Equation(x[8] - 0.4*x[38] >= 0)
    m.Equation(x[9] - 0.4*x[39] >= 0)
    m.Equation(x[10] - 0.24*x[40] >= 0)
    m.Equation(x[11] - 0.24*x[41] >= 0)
    m.Equation(x[3] - 0.8*x[33] <= 0)
    m.Equation(x[4] - 0.8*x[34] <= 0)
    m.Equation(x[5] - 0.8*x[35] <= 0)
    m.Equation(x[6] - 0.5*x[36] <= 0)
    m.Equation(x[7] - 0.5*x[37] <= 0)
    m.Equation(x[8] - 0.7*x[38] <= 0)
    m.Equation(x[9] - 0.7*x[39] <= 0)
    m.Equation(x[10] - 0.58*x[40] <= 0)
    m.Equation(x[11] - 0.58*x[41] <= 0)
    m.Equation(x[85] - x[70] == 60)
    m.Equation(x[86] - x[72] == 90)
    m.Equation(x[87] - x[74] == 103)
    m.Equation(x[88] - x[85] - x[89] == 0)
    m.Equation(x[90] - x[91] - x[92] == 0)
    m.Equation(x[93] - x[87] - x[94] == 0)
    m.Equation(x[88] - x[95] - x[96] == 0)
    m.Equation(x[90] - x[85] - x[97] == 0)
    m.Equation(x[93] - x[86] - x[98] == 0)
    m.Equation(0.2*x[33] - x[3] + x[99] <= 0.2)
    m.Equation(0.2*x[34] - x[4] + x[100] <= 0.2)
    m.Equation(0.2*x[35] - x[5] + x[101] <= 0.2)
    m.Equation(0.25*x[36] - x[6] + x[102] <= 0.25)
    m.Equation(0.25*x[37] - x[7] + x[103] <= 0.25)
    m.Equation(0.4*x[38] - x[8] + x[104] <= 0.4)
    m.Equation(0.4*x[39] - x[9] + x[105] <= 0.4)
    m.Equation(0.24*x[40] - x[10] + x[106] <= 0.24)
    m.Equation(0.24*x[41] - x[11] + x[107] <= 0.24)
    m.Equation(x[99] - x[3] >= 0)
    m.Equation(x[100] - x[4] >= 0)
    m.Equation(x[101] - x[5] >= 0)
    m.Equation(x[102] - x[6] >= 0)
    m.Equation(x[103] - x[7] >= 0)
    m.Equation(x[104] - x[8] >= 0)
    m.Equation(x[105] - x[9] >= 0)
    m.Equation(x[106] - x[10] >= 0)
    m.Equation(x[107] - x[11] >= 0)
    m.Equation(x[99] - 0.6*x[33] <= 0.2)
    m.Equation(x[100] - 0.6*x[34] <= 0.2)
    m.Equation(x[101] - 0.6*x[35] <= 0.2)
    m.Equation(x[102] - 0.25*x[36] <= 0.25)
    m.Equation(x[103] - 0.25*x[37] <= 0.25)
    m.Equation(x[104] - 0.3*x[38] <= 0.4)
    m.Equation(x[105] - 0.3*x[39] <= 0.4)
    m.Equation(x[106] - 0.34*x[40] <= 0.24)
    m.Equation(x[107] - 0.34*x[41] <= 0.24)
    m.Equation(x[12] - 0.4*x[33] <= 0.6)
    m.Equation(x[13] - 0.2*x[36] <= 0.8)
    m.Equation(x[14] - 0.15*x[38] <= 0.85)
    m.Equation(x[15] - 0.3*x[40] <= 0.7)
    m.Equation(x[33] - x[34] >= 0)
    m.Equation(x[34] - x[35] >= 0)
    m.Equation(x[36] - x[37] >= 0)
    m.Equation(x[38] - x[39] >= 0)
    m.Equation(x[40] - x[41] >= 0)
    m.Equation(x[65] - x[3] - x[4] - x[5] == 0)
    m.Equation(x[66] - x[6] - x[7] - x[8] - x[9] == 0)
    m.Equation(x[68] - x[10] - x[11] == 0)
    m.Equation(x[76] - 2000*x[33] - x[96] >= -2000)
    m.Equation(x[80] - 2000*x[34] - x[96] >= -2000)
    m.Equation(x[83] - 2000*x[35] - x[96] >= -2000)
    m.Equation(x[43] - 2000*x[36] - x[97] >= -2000)
    m.Equation(x[47] - 2000*x[37] - x[97] >= -2000)
    m.Equation(x[50] - 2000*x[38] - x[97] >= -2000)
    m.Equation(x[54] - 2000*x[39] - x[97] >= -2000)
    m.Equation(x[57] - 2000*x[40] - x[98] >= -2000)
    m.Equation(x[61] - 2000*x[41] - x[98] >= -2000)
    m.Equation(1049*x[33] + x[76] - x[96] <= 1049)
    m.Equation(1049*x[34] + x[80] - x[96] <= 1049)
    m.Equation(1049*x[35] + x[83] - x[96] <= 1049)
    m.Equation(1065*x[36] + x[43] - x[97] <= 1065)
    m.Equation(1065*x[37] + x[47] - x[97] <= 1065)
    m.Equation(1065*x[38] + x[50] - x[97] <= 1065)
    m.Equation(1065*x[39] + x[54] - x[97] <= 1065)
    m.Equation(1095*x[40] + x[57] - x[98] <= 1095)
    m.Equation(1095*x[41] + x[61] - x[98] <= 1095)
    m.Equation(x[91] - x[86] >= 0)
    m.Equation(x[87] - x[108] >= 0)
    m.Equation(13.94696158*x[110] - 0.309838295393634*x[109] + 24.46510819*x[111] - 7.28623839*x[112]
        - 23.57687014*x[113] <= 0)
    m.Equation(13.94696158*x[115] - 0.309838295393634*x[114] + 24.46510819*x[116] - 7.28623839*x[117]
        - 23.57687014*x[118] <= 0)
    m.Equation(13.94696158*x[120] - 0.309838295393634*x[119] + 24.46510819*x[121] - 7.28623839*x[122]
        - 23.57687014*x[123] <= 0)
    m.Equation(29.29404529*x[125] - 0.309838295393634*x[124] - 108.39408287*x[126] + 442.21990639*x[127]
        - 454.58448169*x[128] <= 0)
    m.Equation(29.29404529*x[130] - 0.309838295393634*x[129] - 108.39408287*x[131] + 442.21990639*x[132]
        - 454.58448169*x[133] <= 0)
    m.Equation(25.92674585*x[135] - 0.309838295393634*x[134] + 18.13482123*x[136] + 22.12766012*x[137]
        - 42.68950769*x[138] <= 0)
    m.Equation(25.92674585*x[140] - 0.309838295393634*x[139] + 18.13482123*x[141] + 22.12766012*x[142]
        - 42.68950769*x[143] <= 0)
    m.Equation(17.4714791*x[145] - 0.309838295393634*x[144] - 39.98407808*x[146] + 134.55943082*x[147]
        - 135.88441782*x[148] <= 0)
    m.Equation(17.4714791*x[150] - 0.309838295393634*x[149] - 39.98407808*x[151] + 134.55943082*x[152]
        - 135.88441782*x[153] <= 0)
    m.Equation(x[89] - 5*x[154] == 0)
    m.Equation(x[92] - 4*x[155] == 0)
    m.Equation(x[94] - 5*x[156] == 0)
    m.Equation(x[77] - x[16] == 0)
    m.Equation(x[113] - x[157] == 0)
    m.Equation(x[81] - x[17] == 0)
    m.Equation(x[118] - x[158] == 0)
    m.Equation(x[84] - x[18] == 0)
    m.Equation(x[123] - x[159] == 0)
    m.Equation(x[44] - x[19] == 0)
    m.Equation(x[128] - x[160] == 0)
    m.Equation(x[48] - x[20] == 0)
    m.Equation(x[133] - x[161] == 0)
    m.Equation(x[51] - x[21] == 0)
    m.Equation(x[138] - x[162] == 0)
    m.Equation(x[55] - x[22] == 0)
    m.Equation(x[143] - x[163] == 0)
    m.Equation(x[58] - x[23] == 0)
    m.Equation(x[148] - x[164] == 0)
    m.Equation(x[62] - x[24] == 0)
    m.Equation(x[153] - x[165] == 0)
    m.Equation(x[79] - x[25] == 0)
    m.Equation(x[46] - x[27] == 0)
    m.Equation(x[53] - x[29] == 0)
    m.Equation(x[60] - x[31] == 0)
    m.Minimize(x[109] + x[114] + x[119] + x[124] + x[129] + x[134] + x[139] + x[144] + x[149])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
