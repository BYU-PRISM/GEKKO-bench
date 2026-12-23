"""4stufen

Set:          X2, MINLPLib
Application:  four membrane pipe modules in feed-and-bleed coupling
Type:         MINLP, minimize
Solver size:  153 variables (48 integer), 98 equations, 4 slacks
Model:        149 variables, 98 constraints (94 equalities), 231 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; nonlinear constraints; functions: log division
              powers; wide coefficient range (4e+08)
Reference:    116329.6706, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       4stufen.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x0 = [1763.656, 3.042, 1800, 241.731, 158.011, 88.847, 5, 18.176, 26.048, 43.416, 241.731, 158.011, 88.847, 
        36.344, 18.176, 26.048, 43.416, 100, 1558.269, 83.72, 69.163, 52.503, 2.956, 3.317, 3.737, 4.248, 176.503, 
        10.861, 11.542, 17.256, 176.572, 154.169, 119.85, 60.852, 147.804, 165.863, 186.858, 212.397, 4, 4, 4, 
        4, 3, 3, 3, 3, 1121.796, 1121.796, 1121.796, 1121.796, 36.344, 10.808, 216.161, 1.225, 2.542, 1, 1, 1, 
        1, 2.1769e-05, 2.1769e-05, 2.1769e-05, 2.1769e-05, 1.299, 1.642, 2.167, 3.069, 1.3, 1.643, 2.169, 3.072, 
        0.001, 0.001, 0.002, 0.002, 8.825, 0.543, 0.577, 0.863, 198000, 12183.696, 12947.373, 19357.594, 0.2, 
        0.027, 0.018, 0.01, 1.1, 0.068, 0.072, 0.108, 2.063, 0.15, 0.142, 0.186, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    lb = [0, 1, 0, 0, 0, 0, 5, 5, 5, 5, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0.001, 0.001, 0.001, 0.001, 1, 1, 1, 
        1, 1, 1, 1, 1, 0.01, 0.01, 0.01, 0.01, 2, 2, 2, 2, 1.26, 1.26, 1.26, 1.26, 0, 0, 0, 0, 10, 1, 2, 1, 0.1675, 
        1, 1, 1, 1, 1.13e-05, 1.13e-05, 1.13e-05, 1.13e-05, 2.9e-07, 2.9e-07, 2.9e-07, 2.9e-07, 3e-07, 3e-07, 
        3e-07, 3e-07, 3e-07, 3e-07, 3e-07, 3e-07, 0.05, 0.05, 0.05, 0.05, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    ub = [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, 6, 6, 6, 6, 6, 6, 6, 6, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 
        1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 
        1, 1, 1, 1]
    ints = {101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 
        122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 
        143, 144, 145, 146, 147, 148}
    x = [m.Var(x0[i], lb=lb[i], ub=ub[i], integer=integer and i in ints) for i in range(149)]
    m.Equation(x[1] - (x[22]*x[18] + x[23]*x[19] + x[24]*x[20] + x[25]*x[21])/x[0] == 0)
    m.Equation(2.77777777777778e-07*x[30]/m.log((x[34] - x[22])/(x[14] - x[22])) - x[59] == 0)
    m.Equation(2.77777777777778e-07*x[31]/m.log((x[35] - x[23])/(x[15] - x[23])) - x[60] == 0)
    m.Equation(2.77777777777778e-07*x[32]/m.log((x[36] - x[24])/(x[16] - x[24])) - x[61] == 0)
    m.Equation(2.77777777777778e-07*x[33]/m.log((x[37] - x[25])/(x[17] - x[25])) - x[62] == 0)
    m.Equation(x[67] - 1e-05*(12.09*x[34]**2 + 3.66*x[34] - 0.08*x[34]**3 + 0.0002592*x[34]**4) == 0)
    m.Equation(x[68] - 1e-05*(12.09*x[35]**2 + 3.66*x[35] - 0.08*x[35]**3 + 0.0002592*x[35]**4) == 0)
    m.Equation(x[69] - 1e-05*(12.09*x[36]**2 + 3.66*x[36] - 0.08*x[36]**3 + 0.0002592*x[36]**4) == 0)
    m.Equation(x[70] - 1e-05*(12.09*x[37]**2 + 3.66*x[37] - 0.08*x[37]**3 + 0.0002592*x[37]**4) == 0)
    m.Equation(x[71] - 1e-05*(12.09*x[22]**2 + 3.66*x[22] - 0.08*x[22]**3 + 0.0002592*x[22]**4) == 0)
    m.Equation(x[72] - 1e-05*(12.09*x[23]**2 + 3.66*x[23] - 0.08*x[23]**3 + 0.0002592*x[23]**4) == 0)
    m.Equation(x[73] - 1e-05*(12.09*x[24]**2 + 3.66*x[24] - 0.08*x[24]**3 + 0.0002592*x[24]**4) == 0)
    m.Equation(x[74] - 1e-05*(12.09*x[25]**2 + 3.66*x[25] - 0.08*x[25]**3 + 0.0002592*x[25]**4) == 0)
    m.Equation(x[59] - 1.13572384718704e-08*(7936.50793650794*x[42])**0.75 == 0)
    m.Equation(x[60] - 1.13572384718704e-08*(7936.50793650794*x[43])**0.75 == 0)
    m.Equation(x[61] - 1.13572384718704e-08*(7936.50793650794*x[44])**0.75 == 0)
    m.Equation(x[62] - 1.13572384718704e-08*(7936.50793650794*x[45])**0.75 == 0)
    m.Equation(x[6]*x[2] - x[14]*x[10] - x[22]*x[18] == 0)
    m.Equation(x[7]*x[3] - x[15]*x[11] - x[23]*x[19] == 0)
    m.Equation(x[8]*x[4] - x[16]*x[12] - x[24]*x[20] == 0)
    m.Equation(x[9]*x[5] - x[17]*x[13] - x[25]*x[21] == 0)
    m.Equation(x[83] - 2.77777777777778e-05*(x[38]*x[2]) == 0)
    m.Equation(x[84] - 2.77777777777778e-05*(x[39]*x[3]) == 0)
    m.Equation(x[85] - 2.77777777777778e-05*(x[40]*x[4]) == 0)
    m.Equation(x[86] - 2.77777777777778e-05*(x[41]*x[5]) == 0)
    m.Equation(x[75] - x[18]/x[30] == 0)
    m.Equation(x[76] - x[19]/x[31] == 0)
    m.Equation(x[77] - x[20]/x[32] == 0)
    m.Equation(x[78] - x[21]/x[33] == 0)
    m.Equation(x[79] - x[26]*x[46] == 0)
    m.Equation(x[80] - x[27]*x[47] == 0)
    m.Equation(x[81] - x[28]*x[48] == 0)
    m.Equation(x[82] - x[29]*x[49] == 0)
    m.Equation(x[98] - 4.57380420143865*(x[0]*x[1]) == 0)
    m.Equation(x[2] == 1800)
    m.Equation(x[6] == 5)
    m.Equation(x[0] - x[18] - x[19] - x[20] - x[21] == 0)
    m.Equation(x[50] - x[13] == 0)
    m.Equation(x[17] == 100)
    m.Equation(x[3] - x[10] == 0)
    m.Equation(x[7] - x[14] == 0)
    m.Equation(x[52] - x[26] - x[27] - x[28] - x[29] == 0)
    m.Equation(x[53] - x[55] - x[56] - x[57] - x[58] == 0)
    m.Equation(x[54] - x[91] - x[92] - x[93] - x[94] == 0)
    m.Equation(x[51] - x[75] - x[76] - x[77] - x[78] == 0)
    m.Equation(x[4] - x[11] == 0)
    m.Equation(x[8] - x[15] == 0)
    m.Equation(x[5] - x[12] == 0)
    m.Equation(x[9] - x[16] == 0)
    m.Equation(50*x[22] - x[34] == 0)
    m.Equation(50*x[23] - x[35] == 0)
    m.Equation(50*x[24] - x[36] == 0)
    m.Equation(50*x[25] - x[37] == 0)
    m.Equation(x[30] - 65.38084341288*x[38] + 65.38084341288*x[63] == 0)
    m.Equation(x[31] - 65.38084341288*x[39] + 65.38084341288*x[64] == 0)
    m.Equation(x[32] - 65.38084341288*x[40] + 65.38084341288*x[65] == 0)
    m.Equation(x[33] - 65.38084341288*x[41] + 65.38084341288*x[66] == 0)
    m.Equation(x[67] - x[63] - x[71] == 0)
    m.Equation(x[68] - x[64] - x[72] == 0)
    m.Equation(x[69] - x[65] - x[73] == 0)
    m.Equation(x[70] - x[66] - x[74] == 0)
    m.Equation(x[10] - x[2] + x[18] == 0)
    m.Equation(x[11] - x[3] + x[19] == 0)
    m.Equation(x[12] - x[4] + x[20] == 0)
    m.Equation(x[13] - x[5] + x[21] == 0)
    m.Equation(x[26] - 20*x[75] == 0)
    m.Equation(x[27] - 20*x[76] == 0)
    m.Equation(x[28] - 20*x[77] == 0)
    m.Equation(x[29] - 20*x[78] == 0)
    m.Equation(x[46] - 373.932*x[42] == 0)
    m.Equation(x[47] - 373.932*x[43] == 0)
    m.Equation(x[48] - 373.932*x[44] == 0)
    m.Equation(x[49] - 373.932*x[45] == 0)
    m.Equation(x[87] - 5.55555555555556e-06*x[79] == 0)
    m.Equation(x[88] - 5.55555555555556e-06*x[80] == 0)
    m.Equation(x[89] - 5.55555555555556e-06*x[81] == 0)
    m.Equation(x[90] - 5.55555555555556e-06*x[82] == 0)
    m.Equation(x[91] - 1.58730158730159*x[83] - 1.58730158730159*x[87] == 0)
    m.Equation(x[92] - 1.58730158730159*x[84] - 1.58730158730159*x[88] == 0)
    m.Equation(x[93] - 1.58730158730159*x[85] - 1.58730158730159*x[89] == 0)
    m.Equation(x[94] - 1.58730158730159*x[86] - 1.58730158730159*x[90] == 0)
    m.Equation(x[55] - 0.909090909090909*x[87] >= 0)
    m.Equation(x[56] - 0.909090909090909*x[88] >= 0)
    m.Equation(x[57] - 0.909090909090909*x[89] >= 0)
    m.Equation(x[58] - 0.909090909090909*x[90] >= 0)
    m.Equation(x[26] - x[101] - 2*x[105] - 4*x[109] - 8*x[113] - 16*x[117] - 32*x[121] - 64*x[125] - 128*x[129] == 0)
    m.Equation(x[27] - x[102] - 2*x[106] - 4*x[110] - 8*x[114] - 16*x[118] - 32*x[122] - 64*x[126] - 128*x[130] == 0)
    m.Equation(x[28] - x[103] - 2*x[107] - 4*x[111] - 8*x[115] - 16*x[119] - 32*x[123] - 64*x[127] - 128*x[131] == 0)
    m.Equation(x[29] - x[104] - 2*x[108] - 4*x[112] - 8*x[116] - 16*x[120] - 32*x[124] - 64*x[128] - 128*x[132] == 0)
    m.Equation(x[55] - x[133] - 2*x[137] - 4*x[141] - 8*x[145] == 0)
    m.Equation(x[56] - x[134] - 2*x[138] - 4*x[142] - 8*x[146] == 0)
    m.Equation(x[57] - x[135] - 2*x[139] - 4*x[143] - 8*x[147] == 0)
    m.Equation(x[58] - x[136] - 2*x[140] - 4*x[144] - 8*x[148] == 0)
    m.Equation(x[95] == 5047.03634123606)
    m.Equation(x[96] - 292.07386234005*x[53] == 0)
    m.Equation(x[99] - 2103.94993266178*x[54] == 0)
    m.Equation(x[97] - 45.7380420143865*x[0] == 0)
    m.Equation(x[100] - 764.973851088085*x[51] == 0)
    m.Minimize(x[95] + x[96] + x[97] + x[98] + x[99] + x[100] + 3271.22725820856)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
