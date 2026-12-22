"""chain100

Set:          X2, MINLPLib
Application:  Hanging Chain
Type:         NLP, minimize
Solver size:  200 variables (0 integer), 101 equations, 0 slacks
Model:        200 variables, 101 constraints (101 equalities), 400 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; nonlinear constraints; functions: sqrt; fixed variables
Reference:    5.069784611, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       chain100.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x0 = [-2, -1.92, -1.84, -1.76, -1.68, -1.6, -1.52, -1.44, -1.36, -1.28, -1.2, -1.12, -1.04, -0.96, -0.88, -0.8, 
        -0.72, -0.64, -0.56, -0.48, -0.4, -0.32, -0.24, -0.16, -0.0800000000000001, 0, 0.0800000000000001, 0.16, 
        0.24, 0.32, 0.4, 0.48, 0.56, 0.64, 0.72, 0.8, 0.88, 0.96, 1.04, 1.12, 1.2, 1.28, 1.36, 1.44, 1.52, 1.6, 
        1.68, 1.76, 1.84, 1.92, 2, 2.08, 2.16, 2.24, 2.32, 2.4, 2.48, 2.56, 2.64, 2.72, 2.8, 2.88, 2.96, 3.04, 
        3.12, 3.2, 3.28, 3.36, 3.44, 3.52, 3.6, 3.68, 3.76, 3.84, 3.92, 4, 4.08, 4.16, 4.24, 4.32, 4.4, 4.48, 
        4.56, 4.64, 4.72, 4.8, 4.88, 4.96, 5.04, 5.12, 5.2, 5.28, 5.36, 5.44, 5.52, 5.6, 5.68, 5.76, 5.84, 5.92, 
        6, 1, 0.9804, 0.9616, 0.9436, 0.9264, 0.91, 0.8944, 0.8796, 0.8656, 0.8524, 0.84, 0.8284, 0.8176, 0.8076, 
        0.7984, 0.79, 0.7824, 0.7756, 0.7696, 0.7644, 0.76, 0.7564, 0.7536, 0.7516, 0.7504, 0.75, 0.7504, 0.7516, 
        0.7536, 0.7564, 0.76, 0.7644, 0.7696, 0.7756, 0.7824, 0.79, 0.7984, 0.8076, 0.8176, 0.8284, 0.84, 0.8524, 
        0.8656, 0.8796, 0.8944, 0.91, 0.9264, 0.9436, 0.9616, 0.9804, 1, 1.0204, 1.0416, 1.0636, 1.0864, 1.11, 
        1.1344, 1.1596, 1.1856, 1.2124, 1.24, 1.2684, 1.2976, 1.3276, 1.3584, 1.39, 1.4224, 1.4556, 1.4896, 1.5244, 
        1.56, 1.5964, 1.6336, 1.6716, 1.7104, 1.75, 1.7904, 1.8316, 1.8736, 1.9164, 1.96, 2.0044, 2.0496, 2.0956, 
        2.1424, 2.19, 2.2384, 2.2876, 2.3376, 2.3884, 2.44, 2.4924, 2.5456, 2.5996, 2.6544, 2.71, 2.7664, 2.8236, 
        2.8816, 2.9404, 3]
    lb = [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 1, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, 3]
    ub = [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 1, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, 3]
    x = [m.Param(lb[i]) if lb[i] is not None and lb[i] == ub[i]
         else m.Var(x0[i], lb=lb[i], ub=ub[i]) for i in range(202)]
    t0 = m.Intermediate(m.sqrt(x[0]**2 + 1) + m.sqrt(x[1]**2 + 1) + m.sqrt(x[1]**2 + 1) + m.sqrt(x[2]**2 + 1)
        + m.sqrt(x[2]**2 + 1) + m.sqrt(x[3]**2 + 1) + m.sqrt(x[3]**2 + 1) + m.sqrt(x[4]**2 + 1)
        + m.sqrt(x[4]**2 + 1) + m.sqrt(x[5]**2 + 1) + m.sqrt(x[5]**2 + 1) + m.sqrt(x[6]**2 + 1)
        + m.sqrt(x[6]**2 + 1) + m.sqrt(x[7]**2 + 1) + m.sqrt(x[7]**2 + 1) + m.sqrt(x[8]**2 + 1)
        + m.sqrt(x[8]**2 + 1) + m.sqrt(x[9]**2 + 1) + m.sqrt(x[9]**2 + 1) + m.sqrt(x[10]**2 + 1)
        + m.sqrt(x[10]**2 + 1) + m.sqrt(x[11]**2 + 1) + m.sqrt(x[11]**2 + 1) + m.sqrt(x[12]**2 + 1)
        + m.sqrt(x[12]**2 + 1) + m.sqrt(x[13]**2 + 1) + m.sqrt(x[13]**2 + 1) + m.sqrt(x[14]**2 + 1)
        + m.sqrt(x[14]**2 + 1) + m.sqrt(x[15]**2 + 1) + m.sqrt(x[15]**2 + 1) + m.sqrt(x[16]**2 + 1)
        + m.sqrt(x[16]**2 + 1) + m.sqrt(x[17]**2 + 1) + m.sqrt(x[17]**2 + 1) + m.sqrt(x[18]**2 + 1)
        + m.sqrt(x[18]**2 + 1) + m.sqrt(x[19]**2 + 1) + m.sqrt(x[19]**2 + 1) + m.sqrt(x[20]**2 + 1)
        + m.sqrt(x[20]**2 + 1) + m.sqrt(x[21]**2 + 1) + m.sqrt(x[21]**2 + 1) + m.sqrt(x[22]**2 + 1)
        + m.sqrt(x[22]**2 + 1) + m.sqrt(x[23]**2 + 1) + m.sqrt(x[23]**2 + 1) + m.sqrt(x[24]**2 + 1)
        + m.sqrt(x[24]**2 + 1) + m.sqrt(x[25]**2 + 1) + m.sqrt(x[25]**2 + 1) + m.sqrt(x[26]**2 + 1)
        + m.sqrt(x[26]**2 + 1) + m.sqrt(x[27]**2 + 1) + m.sqrt(x[27]**2 + 1) + m.sqrt(x[28]**2 + 1)
        + m.sqrt(x[28]**2 + 1) + m.sqrt(x[29]**2 + 1) + m.sqrt(x[29]**2 + 1) + m.sqrt(x[30]**2 + 1)
        + m.sqrt(x[30]**2 + 1) + m.sqrt(x[31]**2 + 1) + m.sqrt(x[31]**2 + 1) + m.sqrt(x[32]**2 + 1)
        + m.sqrt(x[32]**2 + 1) + m.sqrt(x[33]**2 + 1) + m.sqrt(x[33]**2 + 1) + m.sqrt(x[34]**2 + 1)
        + m.sqrt(x[34]**2 + 1) + m.sqrt(x[35]**2 + 1) + m.sqrt(x[35]**2 + 1) + m.sqrt(x[36]**2 + 1)
        + m.sqrt(x[36]**2 + 1) + m.sqrt(x[37]**2 + 1) + m.sqrt(x[37]**2 + 1) + m.sqrt(x[38]**2 + 1)
        + m.sqrt(x[38]**2 + 1) + m.sqrt(x[39]**2 + 1) + m.sqrt(x[39]**2 + 1) + m.sqrt(x[40]**2 + 1))
    t1 = m.Intermediate(m.sqrt(x[40]**2 + 1) + m.sqrt(x[41]**2 + 1) + m.sqrt(x[41]**2 + 1) + m.sqrt(x[42]**2 + 1)
        + m.sqrt(x[42]**2 + 1) + m.sqrt(x[43]**2 + 1) + m.sqrt(x[43]**2 + 1) + m.sqrt(x[44]**2 + 1)
        + m.sqrt(x[44]**2 + 1) + m.sqrt(x[45]**2 + 1) + m.sqrt(x[45]**2 + 1) + m.sqrt(x[46]**2 + 1)
        + m.sqrt(x[46]**2 + 1) + m.sqrt(x[47]**2 + 1) + m.sqrt(x[47]**2 + 1) + m.sqrt(x[48]**2 + 1)
        + m.sqrt(x[48]**2 + 1) + m.sqrt(x[49]**2 + 1) + m.sqrt(x[49]**2 + 1) + m.sqrt(x[50]**2 + 1)
        + m.sqrt(x[50]**2 + 1) + m.sqrt(x[51]**2 + 1) + m.sqrt(x[51]**2 + 1) + m.sqrt(x[52]**2 + 1)
        + m.sqrt(x[52]**2 + 1) + m.sqrt(x[53]**2 + 1) + m.sqrt(x[53]**2 + 1) + m.sqrt(x[54]**2 + 1)
        + m.sqrt(x[54]**2 + 1) + m.sqrt(x[55]**2 + 1) + m.sqrt(x[55]**2 + 1) + m.sqrt(x[56]**2 + 1)
        + m.sqrt(x[56]**2 + 1) + m.sqrt(x[57]**2 + 1) + m.sqrt(x[57]**2 + 1) + m.sqrt(x[58]**2 + 1)
        + m.sqrt(x[58]**2 + 1) + m.sqrt(x[59]**2 + 1) + m.sqrt(x[59]**2 + 1) + m.sqrt(x[60]**2 + 1)
        + m.sqrt(x[60]**2 + 1) + m.sqrt(x[61]**2 + 1) + m.sqrt(x[61]**2 + 1) + m.sqrt(x[62]**2 + 1)
        + m.sqrt(x[62]**2 + 1) + m.sqrt(x[63]**2 + 1) + m.sqrt(x[63]**2 + 1) + m.sqrt(x[64]**2 + 1)
        + m.sqrt(x[64]**2 + 1) + m.sqrt(x[65]**2 + 1) + m.sqrt(x[65]**2 + 1) + m.sqrt(x[66]**2 + 1)
        + m.sqrt(x[66]**2 + 1) + m.sqrt(x[67]**2 + 1) + m.sqrt(x[67]**2 + 1) + m.sqrt(x[68]**2 + 1)
        + m.sqrt(x[68]**2 + 1) + m.sqrt(x[69]**2 + 1) + m.sqrt(x[69]**2 + 1) + m.sqrt(x[70]**2 + 1)
        + m.sqrt(x[70]**2 + 1) + m.sqrt(x[71]**2 + 1) + m.sqrt(x[71]**2 + 1) + m.sqrt(x[72]**2 + 1)
        + m.sqrt(x[72]**2 + 1) + m.sqrt(x[73]**2 + 1) + m.sqrt(x[73]**2 + 1) + m.sqrt(x[74]**2 + 1)
        + m.sqrt(x[74]**2 + 1) + m.sqrt(x[75]**2 + 1) + m.sqrt(x[75]**2 + 1) + m.sqrt(x[76]**2 + 1)
        + m.sqrt(x[76]**2 + 1) + m.sqrt(x[77]**2 + 1) + m.sqrt(x[77]**2 + 1) + m.sqrt(x[78]**2 + 1)
        + m.sqrt(x[78]**2 + 1) + m.sqrt(x[79]**2 + 1) + m.sqrt(x[79]**2 + 1) + m.sqrt(x[80]**2 + 1))
    t2 = m.Intermediate(m.sqrt(x[80]**2 + 1) + m.sqrt(x[81]**2 + 1) + m.sqrt(x[81]**2 + 1) + m.sqrt(x[82]**2 + 1)
        + m.sqrt(x[82]**2 + 1) + m.sqrt(x[83]**2 + 1) + m.sqrt(x[83]**2 + 1) + m.sqrt(x[84]**2 + 1)
        + m.sqrt(x[84]**2 + 1) + m.sqrt(x[85]**2 + 1) + m.sqrt(x[85]**2 + 1) + m.sqrt(x[86]**2 + 1)
        + m.sqrt(x[86]**2 + 1) + m.sqrt(x[87]**2 + 1) + m.sqrt(x[87]**2 + 1) + m.sqrt(x[88]**2 + 1)
        + m.sqrt(x[88]**2 + 1) + m.sqrt(x[89]**2 + 1) + m.sqrt(x[89]**2 + 1) + m.sqrt(x[90]**2 + 1)
        + m.sqrt(x[90]**2 + 1) + m.sqrt(x[91]**2 + 1) + m.sqrt(x[91]**2 + 1) + m.sqrt(x[92]**2 + 1)
        + m.sqrt(x[92]**2 + 1) + m.sqrt(x[93]**2 + 1) + m.sqrt(x[93]**2 + 1) + m.sqrt(x[94]**2 + 1)
        + m.sqrt(x[94]**2 + 1) + m.sqrt(x[95]**2 + 1) + m.sqrt(x[95]**2 + 1) + m.sqrt(x[96]**2 + 1)
        + m.sqrt(x[96]**2 + 1) + m.sqrt(x[97]**2 + 1) + m.sqrt(x[97]**2 + 1) + m.sqrt(x[98]**2 + 1)
        + m.sqrt(x[98]**2 + 1) + m.sqrt(x[99]**2 + 1) + m.sqrt(x[99]**2 + 1) + m.sqrt(x[100]**2 + 1))
    m.Equation(0.005*(t0 + t1 + t2) == 4)
    m.Equation(x[102] - 0.005*x[0] - 0.005*x[1] - x[101] == 0)
    m.Equation(x[103] - 0.005*x[1] - 0.005*x[2] - x[102] == 0)
    m.Equation(x[104] - 0.005*x[2] - 0.005*x[3] - x[103] == 0)
    m.Equation(x[105] - 0.005*x[3] - 0.005*x[4] - x[104] == 0)
    m.Equation(x[106] - 0.005*x[4] - 0.005*x[5] - x[105] == 0)
    m.Equation(x[107] - 0.005*x[5] - 0.005*x[6] - x[106] == 0)
    m.Equation(x[108] - 0.005*x[6] - 0.005*x[7] - x[107] == 0)
    m.Equation(x[109] - 0.005*x[7] - 0.005*x[8] - x[108] == 0)
    m.Equation(x[110] - 0.005*x[8] - 0.005*x[9] - x[109] == 0)
    m.Equation(x[111] - 0.005*x[9] - 0.005*x[10] - x[110] == 0)
    m.Equation(x[112] - 0.005*x[10] - 0.005*x[11] - x[111] == 0)
    m.Equation(x[113] - 0.005*x[11] - 0.005*x[12] - x[112] == 0)
    m.Equation(x[114] - 0.005*x[12] - 0.005*x[13] - x[113] == 0)
    m.Equation(x[115] - 0.005*x[13] - 0.005*x[14] - x[114] == 0)
    m.Equation(x[116] - 0.005*x[14] - 0.005*x[15] - x[115] == 0)
    m.Equation(x[117] - 0.005*x[15] - 0.005*x[16] - x[116] == 0)
    m.Equation(x[118] - 0.005*x[16] - 0.005*x[17] - x[117] == 0)
    m.Equation(x[119] - 0.005*x[17] - 0.005*x[18] - x[118] == 0)
    m.Equation(x[120] - 0.005*x[18] - 0.005*x[19] - x[119] == 0)
    m.Equation(x[121] - 0.005*x[19] - 0.005*x[20] - x[120] == 0)
    m.Equation(x[122] - 0.005*x[20] - 0.005*x[21] - x[121] == 0)
    m.Equation(x[123] - 0.005*x[21] - 0.005*x[22] - x[122] == 0)
    m.Equation(x[124] - 0.005*x[22] - 0.005*x[23] - x[123] == 0)
    m.Equation(x[125] - 0.005*x[23] - 0.005*x[24] - x[124] == 0)
    m.Equation(x[126] - 0.005*x[24] - 0.005*x[25] - x[125] == 0)
    m.Equation(x[127] - 0.005*x[25] - 0.005*x[26] - x[126] == 0)
    m.Equation(x[128] - 0.005*x[26] - 0.005*x[27] - x[127] == 0)
    m.Equation(x[129] - 0.005*x[27] - 0.005*x[28] - x[128] == 0)
    m.Equation(x[130] - 0.005*x[28] - 0.005*x[29] - x[129] == 0)
    m.Equation(x[131] - 0.005*x[29] - 0.005*x[30] - x[130] == 0)
    m.Equation(x[132] - 0.005*x[30] - 0.005*x[31] - x[131] == 0)
    m.Equation(x[133] - 0.005*x[31] - 0.005*x[32] - x[132] == 0)
    m.Equation(x[134] - 0.005*x[32] - 0.005*x[33] - x[133] == 0)
    m.Equation(x[135] - 0.005*x[33] - 0.005*x[34] - x[134] == 0)
    m.Equation(x[136] - 0.005*x[34] - 0.005*x[35] - x[135] == 0)
    m.Equation(x[137] - 0.005*x[35] - 0.005*x[36] - x[136] == 0)
    m.Equation(x[138] - 0.005*x[36] - 0.005*x[37] - x[137] == 0)
    m.Equation(x[139] - 0.005*x[37] - 0.005*x[38] - x[138] == 0)
    m.Equation(x[140] - 0.005*x[38] - 0.005*x[39] - x[139] == 0)
    m.Equation(x[141] - 0.005*x[39] - 0.005*x[40] - x[140] == 0)
    m.Equation(x[142] - 0.005*x[40] - 0.005*x[41] - x[141] == 0)
    m.Equation(x[143] - 0.005*x[41] - 0.005*x[42] - x[142] == 0)
    m.Equation(x[144] - 0.005*x[42] - 0.005*x[43] - x[143] == 0)
    m.Equation(x[145] - 0.005*x[43] - 0.005*x[44] - x[144] == 0)
    m.Equation(x[146] - 0.005*x[44] - 0.005*x[45] - x[145] == 0)
    m.Equation(x[147] - 0.005*x[45] - 0.005*x[46] - x[146] == 0)
    m.Equation(x[148] - 0.005*x[46] - 0.005*x[47] - x[147] == 0)
    m.Equation(x[149] - 0.005*x[47] - 0.005*x[48] - x[148] == 0)
    m.Equation(x[150] - 0.005*x[48] - 0.005*x[49] - x[149] == 0)
    m.Equation(x[151] - 0.005*x[49] - 0.005*x[50] - x[150] == 0)
    m.Equation(x[152] - 0.005*x[50] - 0.005*x[51] - x[151] == 0)
    m.Equation(x[153] - 0.005*x[51] - 0.005*x[52] - x[152] == 0)
    m.Equation(x[154] - 0.005*x[52] - 0.005*x[53] - x[153] == 0)
    m.Equation(x[155] - 0.005*x[53] - 0.005*x[54] - x[154] == 0)
    m.Equation(x[156] - 0.005*x[54] - 0.005*x[55] - x[155] == 0)
    m.Equation(x[157] - 0.005*x[55] - 0.005*x[56] - x[156] == 0)
    m.Equation(x[158] - 0.005*x[56] - 0.005*x[57] - x[157] == 0)
    m.Equation(x[159] - 0.005*x[57] - 0.005*x[58] - x[158] == 0)
    m.Equation(x[160] - 0.005*x[58] - 0.005*x[59] - x[159] == 0)
    m.Equation(x[161] - 0.005*x[59] - 0.005*x[60] - x[160] == 0)
    m.Equation(x[162] - 0.005*x[60] - 0.005*x[61] - x[161] == 0)
    m.Equation(x[163] - 0.005*x[61] - 0.005*x[62] - x[162] == 0)
    m.Equation(x[164] - 0.005*x[62] - 0.005*x[63] - x[163] == 0)
    m.Equation(x[165] - 0.005*x[63] - 0.005*x[64] - x[164] == 0)
    m.Equation(x[166] - 0.005*x[64] - 0.005*x[65] - x[165] == 0)
    m.Equation(x[167] - 0.005*x[65] - 0.005*x[66] - x[166] == 0)
    m.Equation(x[168] - 0.005*x[66] - 0.005*x[67] - x[167] == 0)
    m.Equation(x[169] - 0.005*x[67] - 0.005*x[68] - x[168] == 0)
    m.Equation(x[170] - 0.005*x[68] - 0.005*x[69] - x[169] == 0)
    m.Equation(x[171] - 0.005*x[69] - 0.005*x[70] - x[170] == 0)
    m.Equation(x[172] - 0.005*x[70] - 0.005*x[71] - x[171] == 0)
    m.Equation(x[173] - 0.005*x[71] - 0.005*x[72] - x[172] == 0)
    m.Equation(x[174] - 0.005*x[72] - 0.005*x[73] - x[173] == 0)
    m.Equation(x[175] - 0.005*x[73] - 0.005*x[74] - x[174] == 0)
    m.Equation(x[176] - 0.005*x[74] - 0.005*x[75] - x[175] == 0)
    m.Equation(x[177] - 0.005*x[75] - 0.005*x[76] - x[176] == 0)
    m.Equation(x[178] - 0.005*x[76] - 0.005*x[77] - x[177] == 0)
    m.Equation(x[179] - 0.005*x[77] - 0.005*x[78] - x[178] == 0)
    m.Equation(x[180] - 0.005*x[78] - 0.005*x[79] - x[179] == 0)
    m.Equation(x[181] - 0.005*x[79] - 0.005*x[80] - x[180] == 0)
    m.Equation(x[182] - 0.005*x[80] - 0.005*x[81] - x[181] == 0)
    m.Equation(x[183] - 0.005*x[81] - 0.005*x[82] - x[182] == 0)
    m.Equation(x[184] - 0.005*x[82] - 0.005*x[83] - x[183] == 0)
    m.Equation(x[185] - 0.005*x[83] - 0.005*x[84] - x[184] == 0)
    m.Equation(x[186] - 0.005*x[84] - 0.005*x[85] - x[185] == 0)
    m.Equation(x[187] - 0.005*x[85] - 0.005*x[86] - x[186] == 0)
    m.Equation(x[188] - 0.005*x[86] - 0.005*x[87] - x[187] == 0)
    m.Equation(x[189] - 0.005*x[87] - 0.005*x[88] - x[188] == 0)
    m.Equation(x[190] - 0.005*x[88] - 0.005*x[89] - x[189] == 0)
    m.Equation(x[191] - 0.005*x[89] - 0.005*x[90] - x[190] == 0)
    m.Equation(x[192] - 0.005*x[90] - 0.005*x[91] - x[191] == 0)
    m.Equation(x[193] - 0.005*x[91] - 0.005*x[92] - x[192] == 0)
    m.Equation(x[194] - 0.005*x[92] - 0.005*x[93] - x[193] == 0)
    m.Equation(x[195] - 0.005*x[93] - 0.005*x[94] - x[194] == 0)
    m.Equation(x[196] - 0.005*x[94] - 0.005*x[95] - x[195] == 0)
    m.Equation(x[197] - 0.005*x[95] - 0.005*x[96] - x[196] == 0)
    m.Equation(x[198] - 0.005*x[96] - 0.005*x[97] - x[197] == 0)
    m.Equation(x[199] - 0.005*x[97] - 0.005*x[98] - x[198] == 0)
    m.Equation(x[200] - 0.005*x[98] - 0.005*x[99] - x[199] == 0)
    m.Equation(x[201] - 0.005*x[99] - 0.005*x[100] - x[200] == 0)
    t3 = m.Intermediate(m.sqrt(x[0]**2 + 1)*x[101] + m.sqrt(x[1]**2 + 1)*x[102] + m.sqrt(x[1]**2 + 1)*x[102]
        + m.sqrt(x[2]**2 + 1)*x[103] + m.sqrt(x[2]**2 + 1)*x[103] + m.sqrt(x[3]**2 + 1)*x[104]
        + m.sqrt(x[3]**2 + 1)*x[104] + m.sqrt(x[4]**2 + 1)*x[105] + m.sqrt(x[4]**2 + 1)*x[105]
        + m.sqrt(x[5]**2 + 1)*x[106] + m.sqrt(x[5]**2 + 1)*x[106] + m.sqrt(x[6]**2 + 1)*x[107]
        + m.sqrt(x[6]**2 + 1)*x[107] + m.sqrt(x[7]**2 + 1)*x[108] + m.sqrt(x[7]**2 + 1)*x[108]
        + m.sqrt(x[8]**2 + 1)*x[109] + m.sqrt(x[8]**2 + 1)*x[109] + m.sqrt(x[9]**2 + 1)*x[110]
        + m.sqrt(x[9]**2 + 1)*x[110] + m.sqrt(x[10]**2 + 1)*x[111] + m.sqrt(x[10]**2 + 1)*x[111]
        + m.sqrt(x[11]**2 + 1)*x[112] + m.sqrt(x[11]**2 + 1)*x[112] + m.sqrt(x[12]**2 + 1)*x[113]
        + m.sqrt(x[12]**2 + 1)*x[113] + m.sqrt(x[13]**2 + 1)*x[114] + m.sqrt(x[13]**2 + 1)*x[114]
        + m.sqrt(x[14]**2 + 1)*x[115] + m.sqrt(x[14]**2 + 1)*x[115] + m.sqrt(x[15]**2 + 1)*x[116]
        + m.sqrt(x[15]**2 + 1)*x[116] + m.sqrt(x[16]**2 + 1)*x[117] + m.sqrt(x[16]**2 + 1)*x[117]
        + m.sqrt(x[17]**2 + 1)*x[118] + m.sqrt(x[17]**2 + 1)*x[118] + m.sqrt(x[18]**2 + 1)*x[119]
        + m.sqrt(x[18]**2 + 1)*x[119] + m.sqrt(x[19]**2 + 1)*x[120] + m.sqrt(x[19]**2 + 1)*x[120]
        + m.sqrt(x[20]**2 + 1)*x[121] + m.sqrt(x[20]**2 + 1)*x[121] + m.sqrt(x[21]**2 + 1)*x[122]
        + m.sqrt(x[21]**2 + 1)*x[122] + m.sqrt(x[22]**2 + 1)*x[123] + m.sqrt(x[22]**2 + 1)*x[123]
        + m.sqrt(x[23]**2 + 1)*x[124] + m.sqrt(x[23]**2 + 1)*x[124] + m.sqrt(x[24]**2 + 1)*x[125]
        + m.sqrt(x[24]**2 + 1)*x[125] + m.sqrt(x[25]**2 + 1)*x[126] + m.sqrt(x[25]**2 + 1)*x[126]
        + m.sqrt(x[26]**2 + 1)*x[127] + m.sqrt(x[26]**2 + 1)*x[127] + m.sqrt(x[27]**2 + 1)*x[128]
        + m.sqrt(x[27]**2 + 1)*x[128] + m.sqrt(x[28]**2 + 1)*x[129] + m.sqrt(x[28]**2 + 1)*x[129]
        + m.sqrt(x[29]**2 + 1)*x[130] + m.sqrt(x[29]**2 + 1)*x[130] + m.sqrt(x[30]**2 + 1)*x[131]
        + m.sqrt(x[30]**2 + 1)*x[131] + m.sqrt(x[31]**2 + 1)*x[132] + m.sqrt(x[31]**2 + 1)*x[132]
        + m.sqrt(x[32]**2 + 1)*x[133] + m.sqrt(x[32]**2 + 1)*x[133] + m.sqrt(x[33]**2 + 1)*x[134]
        + m.sqrt(x[33]**2 + 1)*x[134] + m.sqrt(x[34]**2 + 1)*x[135] + m.sqrt(x[34]**2 + 1)*x[135]
        + m.sqrt(x[35]**2 + 1)*x[136] + m.sqrt(x[35]**2 + 1)*x[136] + m.sqrt(x[36]**2 + 1)*x[137]
        + m.sqrt(x[36]**2 + 1)*x[137] + m.sqrt(x[37]**2 + 1)*x[138] + m.sqrt(x[37]**2 + 1)*x[138]
        + m.sqrt(x[38]**2 + 1)*x[139] + m.sqrt(x[38]**2 + 1)*x[139] + m.sqrt(x[39]**2 + 1)*x[140]
        + m.sqrt(x[39]**2 + 1)*x[140] + m.sqrt(x[40]**2 + 1)*x[141])
    t4 = m.Intermediate(m.sqrt(x[40]**2 + 1)*x[141] + m.sqrt(x[41]**2 + 1)*x[142] + m.sqrt(x[41]**2 + 1)*x[142]
        + m.sqrt(x[42]**2 + 1)*x[143] + m.sqrt(x[42]**2 + 1)*x[143] + m.sqrt(x[43]**2 + 1)*x[144]
        + m.sqrt(x[43]**2 + 1)*x[144] + m.sqrt(x[44]**2 + 1)*x[145] + m.sqrt(x[44]**2 + 1)*x[145]
        + m.sqrt(x[45]**2 + 1)*x[146] + m.sqrt(x[45]**2 + 1)*x[146] + m.sqrt(x[46]**2 + 1)*x[147]
        + m.sqrt(x[46]**2 + 1)*x[147] + m.sqrt(x[47]**2 + 1)*x[148] + m.sqrt(x[47]**2 + 1)*x[148]
        + m.sqrt(x[48]**2 + 1)*x[149] + m.sqrt(x[48]**2 + 1)*x[149] + m.sqrt(x[49]**2 + 1)*x[150]
        + m.sqrt(x[49]**2 + 1)*x[150] + m.sqrt(x[50]**2 + 1)*x[151] + m.sqrt(x[50]**2 + 1)*x[151]
        + m.sqrt(x[51]**2 + 1)*x[152] + m.sqrt(x[51]**2 + 1)*x[152] + m.sqrt(x[52]**2 + 1)*x[153]
        + m.sqrt(x[52]**2 + 1)*x[153] + m.sqrt(x[53]**2 + 1)*x[154] + m.sqrt(x[53]**2 + 1)*x[154]
        + m.sqrt(x[54]**2 + 1)*x[155] + m.sqrt(x[54]**2 + 1)*x[155] + m.sqrt(x[55]**2 + 1)*x[156]
        + m.sqrt(x[55]**2 + 1)*x[156] + m.sqrt(x[56]**2 + 1)*x[157] + m.sqrt(x[56]**2 + 1)*x[157]
        + m.sqrt(x[57]**2 + 1)*x[158] + m.sqrt(x[57]**2 + 1)*x[158] + m.sqrt(x[58]**2 + 1)*x[159]
        + m.sqrt(x[58]**2 + 1)*x[159] + m.sqrt(x[59]**2 + 1)*x[160] + m.sqrt(x[59]**2 + 1)*x[160]
        + m.sqrt(x[60]**2 + 1)*x[161] + m.sqrt(x[60]**2 + 1)*x[161] + m.sqrt(x[61]**2 + 1)*x[162]
        + m.sqrt(x[61]**2 + 1)*x[162] + m.sqrt(x[62]**2 + 1)*x[163] + m.sqrt(x[62]**2 + 1)*x[163]
        + m.sqrt(x[63]**2 + 1)*x[164] + m.sqrt(x[63]**2 + 1)*x[164] + m.sqrt(x[64]**2 + 1)*x[165]
        + m.sqrt(x[64]**2 + 1)*x[165] + m.sqrt(x[65]**2 + 1)*x[166] + m.sqrt(x[65]**2 + 1)*x[166]
        + m.sqrt(x[66]**2 + 1)*x[167] + m.sqrt(x[66]**2 + 1)*x[167] + m.sqrt(x[67]**2 + 1)*x[168]
        + m.sqrt(x[67]**2 + 1)*x[168] + m.sqrt(x[68]**2 + 1)*x[169] + m.sqrt(x[68]**2 + 1)*x[169]
        + m.sqrt(x[69]**2 + 1)*x[170] + m.sqrt(x[69]**2 + 1)*x[170] + m.sqrt(x[70]**2 + 1)*x[171]
        + m.sqrt(x[70]**2 + 1)*x[171] + m.sqrt(x[71]**2 + 1)*x[172] + m.sqrt(x[71]**2 + 1)*x[172]
        + m.sqrt(x[72]**2 + 1)*x[173] + m.sqrt(x[72]**2 + 1)*x[173] + m.sqrt(x[73]**2 + 1)*x[174]
        + m.sqrt(x[73]**2 + 1)*x[174] + m.sqrt(x[74]**2 + 1)*x[175] + m.sqrt(x[74]**2 + 1)*x[175]
        + m.sqrt(x[75]**2 + 1)*x[176] + m.sqrt(x[75]**2 + 1)*x[176] + m.sqrt(x[76]**2 + 1)*x[177]
        + m.sqrt(x[76]**2 + 1)*x[177] + m.sqrt(x[77]**2 + 1)*x[178] + m.sqrt(x[77]**2 + 1)*x[178]
        + m.sqrt(x[78]**2 + 1)*x[179] + m.sqrt(x[78]**2 + 1)*x[179] + m.sqrt(x[79]**2 + 1)*x[180]
        + m.sqrt(x[79]**2 + 1)*x[180] + m.sqrt(x[80]**2 + 1)*x[181])
    t5 = m.Intermediate(m.sqrt(x[80]**2 + 1)*x[181] + m.sqrt(x[81]**2 + 1)*x[182] + m.sqrt(x[81]**2 + 1)*x[182]
        + m.sqrt(x[82]**2 + 1)*x[183] + m.sqrt(x[82]**2 + 1)*x[183] + m.sqrt(x[83]**2 + 1)*x[184]
        + m.sqrt(x[83]**2 + 1)*x[184] + m.sqrt(x[84]**2 + 1)*x[185] + m.sqrt(x[84]**2 + 1)*x[185]
        + m.sqrt(x[85]**2 + 1)*x[186] + m.sqrt(x[85]**2 + 1)*x[186] + m.sqrt(x[86]**2 + 1)*x[187]
        + m.sqrt(x[86]**2 + 1)*x[187] + m.sqrt(x[87]**2 + 1)*x[188] + m.sqrt(x[87]**2 + 1)*x[188]
        + m.sqrt(x[88]**2 + 1)*x[189] + m.sqrt(x[88]**2 + 1)*x[189] + m.sqrt(x[89]**2 + 1)*x[190]
        + m.sqrt(x[89]**2 + 1)*x[190] + m.sqrt(x[90]**2 + 1)*x[191] + m.sqrt(x[90]**2 + 1)*x[191]
        + m.sqrt(x[91]**2 + 1)*x[192] + m.sqrt(x[91]**2 + 1)*x[192] + m.sqrt(x[92]**2 + 1)*x[193]
        + m.sqrt(x[92]**2 + 1)*x[193] + m.sqrt(x[93]**2 + 1)*x[194] + m.sqrt(x[93]**2 + 1)*x[194]
        + m.sqrt(x[94]**2 + 1)*x[195] + m.sqrt(x[94]**2 + 1)*x[195] + m.sqrt(x[95]**2 + 1)*x[196]
        + m.sqrt(x[95]**2 + 1)*x[196] + m.sqrt(x[96]**2 + 1)*x[197] + m.sqrt(x[96]**2 + 1)*x[197]
        + m.sqrt(x[97]**2 + 1)*x[198] + m.sqrt(x[97]**2 + 1)*x[198] + m.sqrt(x[98]**2 + 1)*x[199]
        + m.sqrt(x[98]**2 + 1)*x[199] + m.sqrt(x[99]**2 + 1)*x[200] + m.sqrt(x[99]**2 + 1)*x[200]
        + m.sqrt(x[100]**2 + 1)*x[201])
    m.Minimize(0.005*(t3 + t4 + t5))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
