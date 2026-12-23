"""ex8_3_8

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  chemical reactor network design
Type:         NLP, minimize
Solver size:  126 variables (0 integer), 93 equations, 0 slacks
Model:        126 variables, 93 constraints (93 equalities), 128 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    -3.2561190337, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       ex8_3_8.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(50, lb=0, ub=1000) for _ in range(5)]
    x += [m.Var(0.2, lb=0, ub=10) for _ in range(25)]
    x += [m.Var(100, lb=0, ub=1000) for _ in range(5)]
    x += [m.Var(0.2, lb=0, ub=10) for _ in range(25)]
    x += [m.Var(50, lb=0, ub=1000) for _ in range(30)]
    x.append(m.Var(100, lb=0, ub=1000))
    x += [m.Var(0.2, lb=0, ub=10) for _ in range(5)]
    x += [m.Var(1, lb=0, ub=10000) for _ in range(5)]
    x += [m.Var(0, lb=0, ub=10000) for _ in range(20)]
    x += [m.Var(50, lb=0, ub=1000) for _ in range(5)]
    m.Equation(x[5]*x[0] - 6*x[121] - x[35]*x[60] - x[40]*x[65] - x[45]*x[70] - x[50]*x[75] - x[55]*x[80] == 0)
    m.Equation(x[6]*x[0] - x[36]*x[60] - x[41]*x[65] - x[46]*x[70] - x[51]*x[75] - x[56]*x[80] == 0)
    m.Equation(x[7]*x[0] - x[37]*x[60] - x[42]*x[65] - x[47]*x[70] - x[52]*x[75] - x[57]*x[80] == 0)
    m.Equation(x[8]*x[0] - x[38]*x[60] - x[43]*x[65] - x[48]*x[70] - x[53]*x[75] - x[58]*x[80] == 0)
    m.Equation(x[9]*x[0] - x[39]*x[60] - x[44]*x[65] - x[49]*x[70] - x[54]*x[75] - x[59]*x[80] == 0)
    m.Equation(x[10]*x[1] - 6*x[122] - x[35]*x[61] - x[40]*x[66] - x[45]*x[71] - x[50]*x[76] - x[55]*x[81] == 0)
    m.Equation(x[11]*x[1] - x[36]*x[61] - x[41]*x[66] - x[46]*x[71] - x[51]*x[76] - x[56]*x[81] == 0)
    m.Equation(x[12]*x[1] - x[37]*x[61] - x[42]*x[66] - x[47]*x[71] - x[52]*x[76] - x[57]*x[81] == 0)
    m.Equation(x[13]*x[1] - x[38]*x[61] - x[43]*x[66] - x[48]*x[71] - x[53]*x[76] - x[58]*x[81] == 0)
    m.Equation(x[14]*x[1] - x[39]*x[61] - x[44]*x[66] - x[49]*x[71] - x[54]*x[76] - x[59]*x[81] == 0)
    m.Equation(x[15]*x[2] - 6*x[123] - x[35]*x[62] - x[40]*x[67] - x[45]*x[72] - x[50]*x[77] - x[55]*x[82] == 0)
    m.Equation(x[16]*x[2] - x[36]*x[62] - x[41]*x[67] - x[46]*x[72] - x[51]*x[77] - x[56]*x[82] == 0)
    m.Equation(x[17]*x[2] - x[37]*x[62] - x[42]*x[67] - x[47]*x[72] - x[52]*x[77] - x[57]*x[82] == 0)
    m.Equation(x[18]*x[2] - x[38]*x[62] - x[43]*x[67] - x[48]*x[72] - x[53]*x[77] - x[58]*x[82] == 0)
    m.Equation(x[19]*x[2] - x[39]*x[62] - x[44]*x[67] - x[49]*x[72] - x[54]*x[77] - x[59]*x[82] == 0)
    m.Equation(x[20]*x[3] - 6*x[124] - x[35]*x[63] - x[40]*x[68] - x[45]*x[73] - x[50]*x[78] - x[55]*x[83] == 0)
    m.Equation(x[21]*x[3] - x[36]*x[63] - x[41]*x[68] - x[46]*x[73] - x[51]*x[78] - x[56]*x[83] == 0)
    m.Equation(x[22]*x[3] - x[37]*x[63] - x[42]*x[68] - x[47]*x[73] - x[52]*x[78] - x[57]*x[83] == 0)
    m.Equation(x[23]*x[3] - x[38]*x[63] - x[43]*x[68] - x[48]*x[73] - x[53]*x[78] - x[58]*x[83] == 0)
    m.Equation(x[24]*x[3] - x[39]*x[63] - x[44]*x[68] - x[49]*x[73] - x[54]*x[78] - x[59]*x[83] == 0)
    m.Equation(x[25]*x[4] - 6*x[125] - x[35]*x[64] - x[40]*x[69] - x[45]*x[74] - x[50]*x[79] - x[55]*x[84] == 0)
    m.Equation(x[26]*x[4] - x[36]*x[64] - x[41]*x[69] - x[46]*x[74] - x[51]*x[79] - x[56]*x[84] == 0)
    m.Equation(x[27]*x[4] - x[37]*x[64] - x[42]*x[69] - x[47]*x[74] - x[52]*x[79] - x[57]*x[84] == 0)
    m.Equation(x[28]*x[4] - x[38]*x[64] - x[43]*x[69] - x[48]*x[74] - x[53]*x[79] - x[58]*x[84] == 0)
    m.Equation(x[29]*x[4] - x[39]*x[64] - x[44]*x[69] - x[49]*x[74] - x[54]*x[79] - x[59]*x[84] == 0)
    m.Equation(x[35]*x[30] - x[5]*x[0] - x[96]*(-x[101] - x[103]) == 0)
    m.Equation(x[36]*x[30] - x[6]*x[0] - x[96]*(x[101] - x[102] - x[104]) == 0)
    m.Equation(x[37]*x[30] - x[7]*x[0] - x[96]*x[102] == 0)
    m.Equation(x[38]*x[30] - x[8]*x[0] - x[96]*x[103] == 0)
    m.Equation(x[39]*x[30] - x[9]*x[0] - x[96]*x[104] == 0)
    m.Equation(x[40]*x[31] - x[10]*x[1] - x[97]*(-x[105] - x[107]) == 0)
    m.Equation(x[41]*x[31] - x[11]*x[1] - x[97]*(x[105] - x[106] - x[108]) == 0)
    m.Equation(x[42]*x[31] - x[12]*x[1] - x[97]*x[106] == 0)
    m.Equation(x[43]*x[31] - x[13]*x[1] - x[97]*x[107] == 0)
    m.Equation(x[44]*x[31] - x[14]*x[1] - x[97]*x[108] == 0)
    m.Equation(x[45]*x[32] - x[15]*x[2] - x[98]*(-x[109] - x[111]) == 0)
    m.Equation(x[46]*x[32] - x[16]*x[2] - x[98]*(x[109] - x[110] - x[112]) == 0)
    m.Equation(x[47]*x[32] - x[17]*x[2] - x[98]*x[110] == 0)
    m.Equation(x[48]*x[32] - x[18]*x[2] - x[98]*x[111] == 0)
    m.Equation(x[49]*x[32] - x[19]*x[2] - x[98]*x[112] == 0)
    m.Equation(x[50]*x[33] - x[20]*x[3] - x[99]*(-x[113] - x[115]) == 0)
    m.Equation(x[51]*x[33] - x[21]*x[3] - x[99]*(x[113] - x[114] - x[116]) == 0)
    m.Equation(x[52]*x[33] - x[22]*x[3] - x[99]*x[114] == 0)
    m.Equation(x[53]*x[33] - x[23]*x[3] - x[99]*x[115] == 0)
    m.Equation(x[54]*x[33] - x[24]*x[3] - x[99]*x[116] == 0)
    m.Equation(x[55]*x[34] - x[25]*x[4] - x[100]*(-x[117] - x[119]) == 0)
    m.Equation(x[56]*x[34] - x[26]*x[4] - x[100]*(x[117] - x[118] - x[120]) == 0)
    m.Equation(x[57]*x[34] - x[27]*x[4] - x[100]*x[118] == 0)
    m.Equation(x[58]*x[34] - x[28]*x[4] - x[100]*x[119] == 0)
    m.Equation(x[59]*x[34] - x[29]*x[4] - x[100]*x[120] == 0)
    m.Equation(x[101] - x[35]*x[35] == 0)
    m.Equation(x[105] - x[40]*x[40] == 0)
    m.Equation(x[109] - x[45]*x[45] == 0)
    m.Equation(x[113] - x[50]*x[50] == 0)
    m.Equation(x[117] - x[55]*x[55] == 0)
    m.Equation(x[104] - 0.1*(x[36]*x[36]) == 0)
    m.Equation(x[108] - 0.1*(x[41]*x[41]) == 0)
    m.Equation(x[112] - 0.1*(x[46]*x[46]) == 0)
    m.Equation(x[116] - 0.1*(x[51]*x[51]) == 0)
    m.Equation(x[120] - 0.1*(x[56]*x[56]) == 0)
    m.Equation(x[90]*x[91] - x[85]*x[35] - x[86]*x[40] - x[87]*x[45] - x[88]*x[50] - x[89]*x[55] == 0)
    m.Equation(x[90]*x[92] - x[85]*x[36] - x[86]*x[41] - x[87]*x[46] - x[88]*x[51] - x[89]*x[56] == 0)
    m.Equation(x[90]*x[93] - x[85]*x[37] - x[86]*x[42] - x[87]*x[47] - x[88]*x[52] - x[89]*x[57] == 0)
    m.Equation(x[90]*x[94] - x[85]*x[38] - x[86]*x[43] - x[87]*x[48] - x[88]*x[53] - x[89]*x[58] == 0)
    m.Equation(x[90]*x[95] - x[85]*x[39] - x[86]*x[44] - x[87]*x[49] - x[88]*x[54] - x[89]*x[59] == 0)
    m.Equation(-x[121] - x[122] - x[123] - x[124] - x[125] == -100)
    m.Equation(x[0] - x[60] - x[65] - x[70] - x[75] - x[80] - x[121] == 0)
    m.Equation(x[1] - x[61] - x[66] - x[71] - x[76] - x[81] - x[122] == 0)
    m.Equation(x[2] - x[62] - x[67] - x[72] - x[77] - x[82] - x[123] == 0)
    m.Equation(x[3] - x[63] - x[68] - x[73] - x[78] - x[83] - x[124] == 0)
    m.Equation(x[4] - x[64] - x[69] - x[74] - x[79] - x[84] - x[125] == 0)
    m.Equation(x[30] - x[0] == 0)
    m.Equation(x[31] - x[1] == 0)
    m.Equation(x[32] - x[2] == 0)
    m.Equation(x[33] - x[3] == 0)
    m.Equation(x[34] - x[4] == 0)
    m.Equation(x[102] - 0.6*x[36] == 0)
    m.Equation(x[106] - 0.6*x[41] == 0)
    m.Equation(x[110] - 0.6*x[46] == 0)
    m.Equation(x[114] - 0.6*x[51] == 0)
    m.Equation(x[118] - 0.6*x[56] == 0)
    m.Equation(x[103] - 0.6*x[35] == 0)
    m.Equation(x[107] - 0.6*x[40] == 0)
    m.Equation(x[111] - 0.6*x[45] == 0)
    m.Equation(x[115] - 0.6*x[50] == 0)
    m.Equation(x[119] - 0.6*x[55] == 0)
    m.Equation(x[30] - x[60] - x[61] - x[62] - x[63] - x[64] - x[85] == 0)
    m.Equation(x[31] - x[65] - x[66] - x[67] - x[68] - x[69] - x[86] == 0)
    m.Equation(x[32] - x[70] - x[71] - x[72] - x[73] - x[74] - x[87] == 0)
    m.Equation(x[33] - x[75] - x[76] - x[77] - x[78] - x[79] - x[88] == 0)
    m.Equation(x[34] - x[80] - x[81] - x[82] - x[83] - x[84] - x[89] == 0)
    m.Equation(x[90] - x[85] - x[86] - x[87] - x[88] - x[89] == 0)
    m.Equation(x[91] == 0.3)
    m.Minimize(-x[93])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
