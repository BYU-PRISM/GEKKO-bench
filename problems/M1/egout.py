"""egout

Set:          M1, MIPLIB 3
Application:  drainage system design, 42 nodes, 55 arcs
Type:         MILP, minimize
Solver size:  165 variables (55 integer), 98 equations, 55 slacks
Model:        110 variables, 98 constraints (43 equalities), 392 linear or quadratic nonzeros
Features:     mixed binary; fixed variables
Reference:    568.101, optimal (MIPLIB 3 catalogue)
Checked:      model equals the source; same answer
Source:       egout.gz
Also in:      M5/egout, M5/egout-mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(55)]
    x.append(m.Param(2.45))
    x.append(m.Param(0.61))
    x.append(m.Param(7.91))
    x.append(m.Param(4.54))
    x.append(m.Param(1.14))
    x.append(m.Param(0.28))
    x.append(m.Param(1.13))
    x.append(m.Param(21.46))
    x.append(m.Param(4.64))
    x.append(m.Param(0.31))
    x.append(m.Param(1.24))
    x.append(m.Param(0.07))
    x.append(m.Param(2.41))
    x.append(m.Param(0.39))
    x.append(m.Param(7.41))
    x.append(m.Param(0.07))
    x.append(m.Param(19.22))
    x.append(m.Param(10.49))
    x.append(m.Param(0.88))
    x.append(m.Param(5.7))
    x += [m.Param(0.28) for _ in range(2)]
    x += [m.Param(0.19) for _ in range(2)]
    x.append(m.Param(0.28))
    x.append(m.Param(0.57))
    x.append(m.Param(5.3))
    x.append(m.Param(5.32))
    x.append(m.Param(0.76))
    x.append(m.Param(5.08))
    x.append(m.Param(6.44))
    x += [m.Var(0, lb=0) for _ in range(55)]
    m.Equation(x[55] + x[56] + x[57] + x[58] + x[59] + x[60] + x[61] + x[62] + x[63] + x[64] + x[65] + x[66] + x[67]
        + x[68] + x[69] + x[70] + x[71] + x[72] + x[73] + x[74] + x[75] + x[76] + x[77] + x[78] + x[79]
        + x[80] + x[81] + x[82] + x[83] + x[84] + x[85] - x[86] - x[89] - x[92] - x[96] - x[100] - x[105]
        - x[111] - x[116] - x[119] - x[121] - x[127] - x[136] - x[137] - x[140] == 0)
    m.Equation(x[86] - x[55] + x[87] == 0)
    m.Equation(x[88] - x[56] + x[89] == 0)
    m.Equation(x[91] - x[57] + x[92] == 0)
    m.Equation(x[94] - x[58] == 0)
    m.Equation(x[95] - x[59] - x[93] - x[94] == 0)
    m.Equation(x[108] - x[60] - x[97] == 0)
    m.Equation(x[98] - x[61] == 0)
    m.Equation(x[99] - x[62] == 0)
    m.Equation(x[102] - x[63] - x[101] == 0)
    m.Equation(x[103] - x[64] == 0)
    m.Equation(x[104] - x[65] - x[103] == 0)
    m.Equation(x[107] - x[66] - x[106] == 0)
    m.Equation(x[110] - x[67] - x[109] == 0)
    m.Equation(x[114] - x[68] == 0)
    m.Equation(x[115] - x[69] == 0)
    m.Equation(x[112] - x[70] - x[113] == 0)
    m.Equation(x[118] - x[71] + x[119] == 0)
    m.Equation(x[120] - x[72] - x[117] - x[118] == 0)
    m.Equation(x[126] - x[73] + x[127] == 0)
    m.Equation(x[125] - x[74] - x[126] == 0)
    m.Equation(x[123] - x[75] == 0)
    m.Equation(x[124] - x[76] - x[123] - x[125] == 0)
    m.Equation(x[129] - x[77] - x[128] == 0)
    m.Equation(x[131] - x[78] == 0)
    m.Equation(x[132] - x[79] == 0)
    m.Equation(x[130] - x[80] - x[131] - x[132] == 0)
    m.Equation(x[134] - x[81] - x[133] == 0)
    m.Equation(x[135] - x[82] == 0)
    m.Equation(x[136] - x[83] - x[134] - x[135] + x[138] == 0)
    m.Equation(x[137] - x[84] - x[138] + x[139] == 0)
    m.Equation(x[140] - x[85] - x[139] == 0)
    m.Equation(x[90] - x[87] - x[88] == 0)
    m.Equation(x[93] - x[90] - x[91] == 0)
    m.Equation(x[96] - x[95] + x[97] == 0)
    m.Equation(x[100] - x[98] - x[99] + x[101] == 0)
    m.Equation(x[105] - x[102] - x[104] + x[106] == 0)
    m.Equation(x[109] - x[107] - x[108] == 0)
    m.Equation(x[111] - x[110] - x[112] + x[117] == 0)
    m.Equation(x[113] - x[114] - x[115] + x[116] == 0)
    m.Equation(x[121] - x[120] + x[122] == 0)
    m.Equation(x[128] - x[122] - x[124] == 0)
    m.Equation(x[133] - x[129] - x[130] == 0)
    m.Equation(x[86] - 117.04*x[0] <= 0)
    m.Equation(x[87] - 117.04*x[1] <= 0)
    m.Equation(x[88] - 117.04*x[2] <= 0)
    m.Equation(x[89] - 117.04*x[3] <= 0)
    m.Equation(x[90] - 117.04*x[4] <= 0)
    m.Equation(x[91] - 117.04*x[5] <= 0)
    m.Equation(x[92] - 117.04*x[6] <= 0)
    m.Equation(x[93] - 117.04*x[7] <= 0)
    m.Equation(x[94] - 117.04*x[8] <= 0)
    m.Equation(x[95] - 117.04*x[9] <= 0)
    m.Equation(x[96] - 117.04*x[10] <= 0)
    m.Equation(x[97] - 117.04*x[11] <= 0)
    m.Equation(x[98] - 117.04*x[12] <= 0)
    m.Equation(x[99] - 117.04*x[13] <= 0)
    m.Equation(x[100] - 117.04*x[14] <= 0)
    m.Equation(x[101] - 117.04*x[15] <= 0)
    m.Equation(x[102] - 117.04*x[16] <= 0)
    m.Equation(x[103] - 117.04*x[17] <= 0)
    m.Equation(x[104] - 117.04*x[18] <= 0)
    m.Equation(x[105] - 117.04*x[19] <= 0)
    m.Equation(x[106] - 117.04*x[20] <= 0)
    m.Equation(x[107] - 117.04*x[21] <= 0)
    m.Equation(x[108] - 117.04*x[22] <= 0)
    m.Equation(x[109] - 117.04*x[23] <= 0)
    m.Equation(x[110] - 117.04*x[24] <= 0)
    m.Equation(x[111] - 117.04*x[25] <= 0)
    m.Equation(x[112] - 117.04*x[26] <= 0)
    m.Equation(x[113] - 117.04*x[27] <= 0)
    m.Equation(x[114] - 117.04*x[28] <= 0)
    m.Equation(x[115] - 117.04*x[29] <= 0)
    m.Equation(x[116] - 117.04*x[30] <= 0)
    m.Equation(x[117] - 117.04*x[31] <= 0)
    m.Equation(x[118] - 117.04*x[32] <= 0)
    m.Equation(x[119] - 117.04*x[33] <= 0)
    m.Equation(x[120] - 117.04*x[34] <= 0)
    m.Equation(x[121] - 117.04*x[35] <= 0)
    m.Equation(x[122] - 117.04*x[36] <= 0)
    m.Equation(x[123] - 117.04*x[37] <= 0)
    m.Equation(x[124] - 117.04*x[38] <= 0)
    m.Equation(x[125] - 117.04*x[39] <= 0)
    m.Equation(x[126] - 117.04*x[40] <= 0)
    m.Equation(x[127] - 117.04*x[41] <= 0)
    m.Equation(x[128] - 117.04*x[42] <= 0)
    m.Equation(x[129] - 117.04*x[43] <= 0)
    m.Equation(x[130] - 117.04*x[44] <= 0)
    m.Equation(x[131] - 117.04*x[45] <= 0)
    m.Equation(x[132] - 117.04*x[46] <= 0)
    m.Equation(x[133] - 117.04*x[47] <= 0)
    m.Equation(x[134] - 117.04*x[48] <= 0)
    m.Equation(x[135] - 117.04*x[49] <= 0)
    m.Equation(x[136] - 117.04*x[50] <= 0)
    m.Equation(x[137] - 117.04*x[51] <= 0)
    m.Equation(x[138] - 117.04*x[52] <= 0)
    m.Equation(x[139] - 117.04*x[53] <= 0)
    m.Equation(x[140] - 117.04*x[54] <= 0)
    t0 = m.Intermediate(28.21*x[0] + 18.57*x[1] + 8.45*x[2] + 21.16*x[3] + 28.38*x[4] + 9.8*x[5] + 23.29*x[6] + 5.07*x[7]
        + 6.78*x[8] + 2.9*x[9] + 27.89*x[10] + 10.03*x[11] + 14.74*x[12] + 6.19*x[13] + 22.1*x[14]
        + 15.82*x[15] + 11.33*x[16] + 5.79*x[17] + 3.9*x[18] + 24.79*x[19] + 16.36*x[20] + 3.45*x[21]
        + 2.26*x[22] + 3.86*x[23] + 8.41*x[24] + 26.46*x[25] + 16.01*x[26] + 16.73*x[27] + 11.75*x[28]
        + 3.25*x[29] + 27.41*x[30] + 5.98*x[31] + 21.88*x[32] + 43.71*x[33] + 11.42*x[34] + 23.4*x[35]
        + 7.5*x[36] + 6.73*x[37] + 5.92*x[38] + 9.7*x[39] + 12.67*x[40] + 26.45*x[41] + 2.71*x[42]
        + 5.89*x[43] + 9.85*x[44] + 8.5*x[45] + 9*x[46] + 2.27*x[47] + 6.37*x[48] + 16.2*x[49]
        + 23.58*x[50] + 29.93*x[51] + 6.73*x[52] + 20.66*x[53] + 30.92*x[54] + 0.979*x[86] + 0.034*x[87]
        + 0.016*x[88] + 0.914*x[89] + 0.057*x[90] + 0.016*x[91] + 0.969*x[92] + 0.006*x[93] + 0.01*x[94]
        + 0.002*x[95] + 0.976*x[96] + 0.017*x[97] + 0.027*x[98] + 0.009*x[99] + 0.964*x[100]
        + 0.025*x[101] + 0.015*x[102] + 0.01*x[103] + 0.006*x[104] + 0.97*x[105] + 0.022*x[106]
        + 0.003*x[107] + 0.002*x[108] + 0.004*x[109] + 0.969*x[110])
    t1 = m.Intermediate(0.021*x[111] + 0.026*x[112] + 0.022*x[113] + 0.005*x[114] + 0.971*x[115] + 0.004*x[116] + 0.054*x[117]
        + 0.054*x[118] + 1.017*x[119] + 0.02*x[120] + 0.967*x[121] + 0.011*x[122] + 0.012*x[123]
        + 0.004*x[124] + 0.012*x[125] + 0.024*x[126] + 0.975*x[127] + 0.002*x[128] + 0.004*x[129]
        + 0.018*x[130] + 0.016*x[131] + 0.015*x[132] + 0.001*x[133] + 0.009*x[134] + 0.025*x[135]
        + 0.967*x[136] + 0.98*x[137] + 0.01*x[138] + 0.035*x[139] + 0.978*x[140])
    m.Minimize(t0 + t1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
