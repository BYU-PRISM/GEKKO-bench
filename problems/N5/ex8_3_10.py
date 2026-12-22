"""ex8_3_10

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  chemical reactor network design
Type:         NLP, minimize
Solver size:  142 variables (0 integer), 108 equations, 1 slack
Model:        141 variables, 108 constraints (107 equalities), 161 linear or quadratic nonzeros
Features:     convexity not established; quadratic constraints; functions: division
Reference:    -1.31932565995, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       ex8_3_10.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.2, lb=0, ub=10) for _ in range(2)]
    x += [m.Var(50, lb=0, ub=1000) for _ in range(5)]
    x += [m.Var(0.2, lb=0, ub=10) for _ in range(25)]
    x += [m.Var(100, lb=0, ub=1000) for _ in range(5)]
    x += [m.Var(0.2, lb=0, ub=10) for _ in range(25)]
    x += [m.Var(50, lb=0, ub=1000) for _ in range(30)]
    x.append(m.Var(100, lb=0, ub=1000))
    x += [m.Var(0.2, lb=0, ub=10) for _ in range(3)]
    x += [m.Var(1, lb=0, ub=10000) for _ in range(5)]
    x += [m.Var(0, lb=0, ub=10000) for _ in range(35)]
    x += [m.Var(50, lb=0, ub=1000) for _ in range(5)]
    m.Equation(x[7]*x[2] - x[136] - x[37]*x[62] - x[42]*x[67] - x[47]*x[72] - x[52]*x[77] - x[57]*x[82] == 0)
    m.Equation(x[8]*x[2] - x[38]*x[62] - x[43]*x[67] - x[48]*x[72] - x[53]*x[77] - x[58]*x[82] == 0)
    m.Equation(x[9]*x[2] - x[39]*x[62] - x[44]*x[67] - x[49]*x[72] - x[54]*x[77] - x[59]*x[82] == 0)
    m.Equation(x[10]*x[2] - x[40]*x[62] - x[45]*x[67] - x[50]*x[72] - x[55]*x[77] - x[60]*x[82] == 0)
    m.Equation(x[11]*x[2] - x[41]*x[62] - x[46]*x[67] - x[51]*x[72] - x[56]*x[77] - x[61]*x[82] == 0)
    m.Equation(x[12]*x[3] - x[137] - x[37]*x[63] - x[42]*x[68] - x[47]*x[73] - x[52]*x[78] - x[57]*x[83] == 0)
    m.Equation(x[13]*x[3] - x[38]*x[63] - x[43]*x[68] - x[48]*x[73] - x[53]*x[78] - x[58]*x[83] == 0)
    m.Equation(x[14]*x[3] - x[39]*x[63] - x[44]*x[68] - x[49]*x[73] - x[54]*x[78] - x[59]*x[83] == 0)
    m.Equation(x[15]*x[3] - x[40]*x[63] - x[45]*x[68] - x[50]*x[73] - x[55]*x[78] - x[60]*x[83] == 0)
    m.Equation(x[16]*x[3] - x[41]*x[63] - x[46]*x[68] - x[51]*x[73] - x[56]*x[78] - x[61]*x[83] == 0)
    m.Equation(x[17]*x[4] - x[138] - x[37]*x[64] - x[42]*x[69] - x[47]*x[74] - x[52]*x[79] - x[57]*x[84] == 0)
    m.Equation(x[18]*x[4] - x[38]*x[64] - x[43]*x[69] - x[48]*x[74] - x[53]*x[79] - x[58]*x[84] == 0)
    m.Equation(x[19]*x[4] - x[39]*x[64] - x[44]*x[69] - x[49]*x[74] - x[54]*x[79] - x[59]*x[84] == 0)
    m.Equation(x[20]*x[4] - x[40]*x[64] - x[45]*x[69] - x[50]*x[74] - x[55]*x[79] - x[60]*x[84] == 0)
    m.Equation(x[21]*x[4] - x[41]*x[64] - x[46]*x[69] - x[51]*x[74] - x[56]*x[79] - x[61]*x[84] == 0)
    m.Equation(x[22]*x[5] - x[139] - x[37]*x[65] - x[42]*x[70] - x[47]*x[75] - x[52]*x[80] - x[57]*x[85] == 0)
    m.Equation(x[23]*x[5] - x[38]*x[65] - x[43]*x[70] - x[48]*x[75] - x[53]*x[80] - x[58]*x[85] == 0)
    m.Equation(x[24]*x[5] - x[39]*x[65] - x[44]*x[70] - x[49]*x[75] - x[54]*x[80] - x[59]*x[85] == 0)
    m.Equation(x[25]*x[5] - x[40]*x[65] - x[45]*x[70] - x[50]*x[75] - x[55]*x[80] - x[60]*x[85] == 0)
    m.Equation(x[26]*x[5] - x[41]*x[65] - x[46]*x[70] - x[51]*x[75] - x[56]*x[80] - x[61]*x[85] == 0)
    m.Equation(x[27]*x[6] - x[140] - x[37]*x[66] - x[42]*x[71] - x[47]*x[76] - x[52]*x[81] - x[57]*x[86] == 0)
    m.Equation(x[28]*x[6] - x[38]*x[66] - x[43]*x[71] - x[48]*x[76] - x[53]*x[81] - x[58]*x[86] == 0)
    m.Equation(x[29]*x[6] - x[39]*x[66] - x[44]*x[71] - x[49]*x[76] - x[54]*x[81] - x[59]*x[86] == 0)
    m.Equation(x[30]*x[6] - x[40]*x[66] - x[45]*x[71] - x[50]*x[76] - x[55]*x[81] - x[60]*x[86] == 0)
    m.Equation(x[31]*x[6] - x[41]*x[66] - x[46]*x[71] - x[51]*x[76] - x[56]*x[81] - x[61]*x[86] == 0)
    m.Equation(x[37]*x[32] - x[7]*x[2] - x[96]*(-x[101] - x[102] - 2*x[105]) == 0)
    m.Equation(x[38]*x[32] - x[8]*x[2] - x[96]*(x[103] - x[106]) == 0)
    m.Equation(x[39]*x[32] - x[9]*x[2] - x[96]*(x[104] + x[105] - x[107]) == 0)
    m.Equation(x[40]*x[32] - x[10]*x[2] - x[96]*(x[102] - x[103] - 2*x[104] + x[106] + 2*x[107]) == 0)
    m.Equation(x[41]*x[32] - x[11]*x[2] - x[96]*x[101] == 0)
    m.Equation(x[42]*x[33] - x[12]*x[3] - x[97]*(-x[108] - x[109] - 2*x[112]) == 0)
    m.Equation(x[43]*x[33] - x[13]*x[3] - x[97]*(x[110] - x[113]) == 0)
    m.Equation(x[44]*x[33] - x[14]*x[3] - x[97]*(x[111] + x[112] - x[114]) == 0)
    m.Equation(x[45]*x[33] - x[15]*x[3] - x[97]*(x[109] - x[110] - 2*x[111] + x[113] + 2*x[114]) == 0)
    m.Equation(x[46]*x[33] - x[16]*x[3] - x[97]*x[108] == 0)
    m.Equation(x[47]*x[34] - x[17]*x[4] - x[98]*(-x[115] - x[116] - 2*x[119]) == 0)
    m.Equation(x[48]*x[34] - x[18]*x[4] - x[98]*(x[117] - x[120]) == 0)
    m.Equation(x[49]*x[34] - x[19]*x[4] - x[98]*(x[118] + x[119] - x[121]) == 0)
    m.Equation(x[50]*x[34] - x[20]*x[4] - x[98]*(x[116] - x[117] - 2*x[118] + x[120] + 2*x[121]) == 0)
    m.Equation(x[51]*x[34] - x[21]*x[4] - x[98]*x[115] == 0)
    m.Equation(x[52]*x[35] - x[22]*x[5] - x[99]*(-x[122] - x[123] - 2*x[126]) == 0)
    m.Equation(x[53]*x[35] - x[23]*x[5] - x[99]*(x[124] - x[127]) == 0)
    m.Equation(x[54]*x[35] - x[24]*x[5] - x[99]*(x[125] + x[126] - x[128]) == 0)
    m.Equation(x[55]*x[35] - x[25]*x[5] - x[99]*(x[123] - x[124] - 2*x[125] + x[127] + 2*x[128]) == 0)
    m.Equation(x[56]*x[35] - x[26]*x[5] - x[99]*x[122] == 0)
    m.Equation(x[57]*x[36] - x[27]*x[6] - x[100]*(-x[129] - x[130] - 2*x[133]) == 0)
    m.Equation(x[58]*x[36] - x[28]*x[6] - x[100]*(x[131] - x[134]) == 0)
    m.Equation(x[59]*x[36] - x[29]*x[6] - x[100]*(x[132] + x[133] - x[135]) == 0)
    m.Equation(x[60]*x[36] - x[30]*x[6] - x[100]*(x[130] - x[131] - 2*x[132] + x[134] + 2*x[135]) == 0)
    m.Equation(x[61]*x[36] - x[31]*x[6] - x[100]*x[129] == 0)
    m.Equation(x[104] - 0.18957*(x[40]*x[40]) == 0)
    m.Equation(x[111] - 0.18957*(x[45]*x[45]) == 0)
    m.Equation(x[118] - 0.18957*(x[50]*x[50]) == 0)
    m.Equation(x[125] - 0.18957*(x[55]*x[55]) == 0)
    m.Equation(x[132] - 0.18957*(x[60]*x[60]) == 0)
    m.Equation(x[105] - 0.009598*(x[37]*x[37]) == 0)
    m.Equation(x[112] - 0.009598*(x[42]*x[42]) == 0)
    m.Equation(x[119] - 0.009598*(x[47]*x[47]) == 0)
    m.Equation(x[126] - 0.009598*(x[52]*x[52]) == 0)
    m.Equation(x[133] - 0.009598*(x[57]*x[57]) == 0)
    m.Equation(x[92]*x[93] - x[87]*x[37] - x[88]*x[42] - x[89]*x[47] - x[90]*x[52] - x[91]*x[57] == 0)
    m.Equation(x[92]*x[94] - x[87]*x[38] - x[88]*x[43] - x[89]*x[48] - x[90]*x[53] - x[91]*x[58] == 0)
    m.Equation(x[92]*x[0] - x[87]*x[39] - x[88]*x[44] - x[89]*x[49] - x[90]*x[54] - x[91]*x[59] == 0)
    m.Equation(x[92]*x[1] - x[87]*x[40] - x[88]*x[45] - x[89]*x[50] - x[90]*x[55] - x[91]*x[60] == 0)
    m.Equation(x[92]*x[95] - x[87]*x[41] - x[88]*x[46] - x[89]*x[51] - x[90]*x[56] - x[91]*x[61] == 0)
    m.Equation(-x[136] - x[137] - x[138] - x[139] - x[140] == -100)
    m.Equation(x[2] - x[62] - x[67] - x[72] - x[77] - x[82] - x[136] == 0)
    m.Equation(x[3] - x[63] - x[68] - x[73] - x[78] - x[83] - x[137] == 0)
    m.Equation(x[4] - x[64] - x[69] - x[74] - x[79] - x[84] - x[138] == 0)
    m.Equation(x[5] - x[65] - x[70] - x[75] - x[80] - x[85] - x[139] == 0)
    m.Equation(x[6] - x[66] - x[71] - x[76] - x[81] - x[86] - x[140] == 0)
    m.Equation(x[32] - x[2] == 0)
    m.Equation(x[33] - x[3] == 0)
    m.Equation(x[34] - x[4] == 0)
    m.Equation(x[35] - x[5] == 0)
    m.Equation(x[36] - x[6] == 0)
    m.Equation(x[101] - 0.33384*x[37] == 0)
    m.Equation(x[108] - 0.33384*x[42] == 0)
    m.Equation(x[115] - 0.33384*x[47] == 0)
    m.Equation(x[122] - 0.33384*x[52] == 0)
    m.Equation(x[129] - 0.33384*x[57] == 0)
    m.Equation(x[102] - 0.26687*x[37] == 0)
    m.Equation(x[109] - 0.26687*x[42] == 0)
    m.Equation(x[116] - 0.26687*x[47] == 0)
    m.Equation(x[123] - 0.26687*x[52] == 0)
    m.Equation(x[130] - 0.26687*x[57] == 0)
    m.Equation(x[103] - 0.1494*x[40] == 0)
    m.Equation(x[110] - 0.1494*x[45] == 0)
    m.Equation(x[117] - 0.1494*x[50] == 0)
    m.Equation(x[124] - 0.1494*x[55] == 0)
    m.Equation(x[131] - 0.1494*x[60] == 0)
    m.Equation(x[106] - 0.29425*x[38] == 0)
    m.Equation(x[113] - 0.29425*x[43] == 0)
    m.Equation(x[120] - 0.29425*x[48] == 0)
    m.Equation(x[127] - 0.29425*x[53] == 0)
    m.Equation(x[134] - 0.29425*x[58] == 0)
    m.Equation(x[107] - 0.011932*x[39] == 0)
    m.Equation(x[114] - 0.011932*x[44] == 0)
    m.Equation(x[121] - 0.011932*x[49] == 0)
    m.Equation(x[128] - 0.011932*x[54] == 0)
    m.Equation(x[135] - 0.011932*x[59] == 0)
    m.Equation(x[32] - x[62] - x[63] - x[64] - x[65] - x[66] - x[87] == 0)
    m.Equation(x[33] - x[67] - x[68] - x[69] - x[70] - x[71] - x[88] == 0)
    m.Equation(x[34] - x[72] - x[73] - x[74] - x[75] - x[76] - x[89] == 0)
    m.Equation(x[35] - x[77] - x[78] - x[79] - x[80] - x[81] - x[90] == 0)
    m.Equation(x[36] - x[82] - x[83] - x[84] - x[85] - x[86] - x[91] == 0)
    m.Equation(x[92] - x[87] - x[88] - x[89] - x[90] - x[91] == 0)
    m.Equation(x[96] + x[97] + x[98] + x[99] + x[100] <= 6000)
    m.Minimize(-(x[0]/x[1]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
