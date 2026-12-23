"""ex8_3_6

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  chemical reactor network design
Type:         NLP, minimize
Solver size:  110 variables (0 integer), 76 equations, 0 slacks
Model:        110 variables, 76 constraints (76 equalities), 116 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; quadratic constraints; functions: division
Reference:    -0.5, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       ex8_3_6.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.2, lb=0, ub=10) for _ in range(2)]
    x += [m.Var(50, lb=0, ub=1000) for _ in range(5)]
    x += [m.Var(0.2, lb=0, ub=10) for _ in range(20)]
    x += [m.Var(100, lb=0, ub=1000) for _ in range(5)]
    x += [m.Var(0.2, lb=0, ub=10) for _ in range(20)]
    x += [m.Var(50, lb=0, ub=1000) for _ in range(30)]
    x.append(m.Var(100, lb=0, ub=1000))
    x += [m.Var(0.2, lb=0, ub=10) for _ in range(2)]
    x += [m.Var(1, lb=0, ub=10000) for _ in range(5)]
    x += [m.Var(0, lb=0, ub=10000) for _ in range(15)]
    x += [m.Var(50, lb=0, ub=1000) for _ in range(5)]
    m.Equation(x[7]*x[2] - x[105] - x[32]*x[52] - x[36]*x[57] - x[40]*x[62] - x[44]*x[67] - x[48]*x[72] == 0)
    m.Equation(x[8]*x[2] - x[33]*x[52] - x[37]*x[57] - x[41]*x[62] - x[45]*x[67] - x[49]*x[72] == 0)
    m.Equation(x[9]*x[2] - x[34]*x[52] - x[38]*x[57] - x[42]*x[62] - x[46]*x[67] - x[50]*x[72] == 0)
    m.Equation(x[10]*x[2] - x[35]*x[52] - x[39]*x[57] - x[43]*x[62] - x[47]*x[67] - x[51]*x[72] == 0)
    m.Equation(x[11]*x[3] - x[106] - x[32]*x[53] - x[36]*x[58] - x[40]*x[63] - x[44]*x[68] - x[48]*x[73] == 0)
    m.Equation(x[12]*x[3] - x[33]*x[53] - x[37]*x[58] - x[41]*x[63] - x[45]*x[68] - x[49]*x[73] == 0)
    m.Equation(x[13]*x[3] - x[34]*x[53] - x[38]*x[58] - x[42]*x[63] - x[46]*x[68] - x[50]*x[73] == 0)
    m.Equation(x[14]*x[3] - x[35]*x[53] - x[39]*x[58] - x[43]*x[63] - x[47]*x[68] - x[51]*x[73] == 0)
    m.Equation(x[15]*x[4] - x[107] - x[32]*x[54] - x[36]*x[59] - x[40]*x[64] - x[44]*x[69] - x[48]*x[74] == 0)
    m.Equation(x[16]*x[4] - x[33]*x[54] - x[37]*x[59] - x[41]*x[64] - x[45]*x[69] - x[49]*x[74] == 0)
    m.Equation(x[17]*x[4] - x[34]*x[54] - x[38]*x[59] - x[42]*x[64] - x[46]*x[69] - x[50]*x[74] == 0)
    m.Equation(x[18]*x[4] - x[35]*x[54] - x[39]*x[59] - x[43]*x[64] - x[47]*x[69] - x[51]*x[74] == 0)
    m.Equation(x[19]*x[5] - x[108] - x[32]*x[55] - x[36]*x[60] - x[40]*x[65] - x[44]*x[70] - x[48]*x[75] == 0)
    m.Equation(x[20]*x[5] - x[33]*x[55] - x[37]*x[60] - x[41]*x[65] - x[45]*x[70] - x[49]*x[75] == 0)
    m.Equation(x[21]*x[5] - x[34]*x[55] - x[38]*x[60] - x[42]*x[65] - x[46]*x[70] - x[50]*x[75] == 0)
    m.Equation(x[22]*x[5] - x[35]*x[55] - x[39]*x[60] - x[43]*x[65] - x[47]*x[70] - x[51]*x[75] == 0)
    m.Equation(x[23]*x[6] - x[109] - x[32]*x[56] - x[36]*x[61] - x[40]*x[66] - x[44]*x[71] - x[48]*x[76] == 0)
    m.Equation(x[24]*x[6] - x[33]*x[56] - x[37]*x[61] - x[41]*x[66] - x[45]*x[71] - x[49]*x[76] == 0)
    m.Equation(x[25]*x[6] - x[34]*x[56] - x[38]*x[61] - x[42]*x[66] - x[46]*x[71] - x[50]*x[76] == 0)
    m.Equation(x[26]*x[6] - x[35]*x[56] - x[39]*x[61] - x[43]*x[66] - x[47]*x[71] - x[51]*x[76] == 0)
    m.Equation(x[32]*x[27] - x[7]*x[2] - x[85]*(-x[90] - x[91] - x[92]) == 0)
    m.Equation(x[33]*x[27] - x[8]*x[2] - x[85]*x[90] == 0)
    m.Equation(x[34]*x[27] - x[9]*x[2] - x[85]*x[91] == 0)
    m.Equation(x[35]*x[27] - x[10]*x[2] - x[85]*x[92] == 0)
    m.Equation(x[36]*x[28] - x[11]*x[3] - x[86]*(-x[93] - x[94] - x[95]) == 0)
    m.Equation(x[37]*x[28] - x[12]*x[3] - x[86]*x[93] == 0)
    m.Equation(x[38]*x[28] - x[13]*x[3] - x[86]*x[94] == 0)
    m.Equation(x[39]*x[28] - x[14]*x[3] - x[86]*x[95] == 0)
    m.Equation(x[40]*x[29] - x[15]*x[4] - x[87]*(-x[96] - x[97] - x[98]) == 0)
    m.Equation(x[41]*x[29] - x[16]*x[4] - x[87]*x[96] == 0)
    m.Equation(x[42]*x[29] - x[17]*x[4] - x[87]*x[97] == 0)
    m.Equation(x[43]*x[29] - x[18]*x[4] - x[87]*x[98] == 0)
    m.Equation(x[44]*x[30] - x[19]*x[5] - x[88]*(-x[99] - x[100] - x[101]) == 0)
    m.Equation(x[45]*x[30] - x[20]*x[5] - x[88]*x[99] == 0)
    m.Equation(x[46]*x[30] - x[21]*x[5] - x[88]*x[100] == 0)
    m.Equation(x[47]*x[30] - x[22]*x[5] - x[88]*x[101] == 0)
    m.Equation(x[48]*x[31] - x[23]*x[6] - x[89]*(-x[102] - x[103] - x[104]) == 0)
    m.Equation(x[49]*x[31] - x[24]*x[6] - x[89]*x[102] == 0)
    m.Equation(x[50]*x[31] - x[25]*x[6] - x[89]*x[103] == 0)
    m.Equation(x[51]*x[31] - x[26]*x[6] - x[89]*x[104] == 0)
    m.Equation(x[92] - 0.4*(x[32]*x[32]) == 0)
    m.Equation(x[95] - 0.4*(x[36]*x[36]) == 0)
    m.Equation(x[98] - 0.4*(x[40]*x[40]) == 0)
    m.Equation(x[101] - 0.4*(x[44]*x[44]) == 0)
    m.Equation(x[104] - 0.4*(x[48]*x[48]) == 0)
    m.Equation(x[82]*x[0] - x[77]*x[32] - x[78]*x[36] - x[79]*x[40] - x[80]*x[44] - x[81]*x[48] == 0)
    m.Equation(x[82]*x[83] - x[77]*x[33] - x[78]*x[37] - x[79]*x[41] - x[80]*x[45] - x[81]*x[49] == 0)
    m.Equation(x[82]*x[1] - x[77]*x[34] - x[78]*x[38] - x[79]*x[42] - x[80]*x[46] - x[81]*x[50] == 0)
    m.Equation(x[82]*x[84] - x[77]*x[35] - x[78]*x[39] - x[79]*x[43] - x[80]*x[47] - x[81]*x[51] == 0)
    m.Equation(-x[105] - x[106] - x[107] - x[108] - x[109] == -100)
    m.Equation(x[2] - x[52] - x[57] - x[62] - x[67] - x[72] - x[105] == 0)
    m.Equation(x[3] - x[53] - x[58] - x[63] - x[68] - x[73] - x[106] == 0)
    m.Equation(x[4] - x[54] - x[59] - x[64] - x[69] - x[74] - x[107] == 0)
    m.Equation(x[5] - x[55] - x[60] - x[65] - x[70] - x[75] - x[108] == 0)
    m.Equation(x[6] - x[56] - x[61] - x[66] - x[71] - x[76] - x[109] == 0)
    m.Equation(x[27] - x[2] == 0)
    m.Equation(x[28] - x[3] == 0)
    m.Equation(x[29] - x[4] == 0)
    m.Equation(x[30] - x[5] == 0)
    m.Equation(x[31] - x[6] == 0)
    m.Equation(x[90] == 0.025)
    m.Equation(x[93] == 0.025)
    m.Equation(x[96] == 0.025)
    m.Equation(x[99] == 0.025)
    m.Equation(x[102] == 0.025)
    m.Equation(x[91] - 0.2*x[32] == 0)
    m.Equation(x[94] - 0.2*x[36] == 0)
    m.Equation(x[97] - 0.2*x[40] == 0)
    m.Equation(x[100] - 0.2*x[44] == 0)
    m.Equation(x[103] - 0.2*x[48] == 0)
    m.Equation(x[27] - x[52] - x[53] - x[54] - x[55] - x[56] - x[77] == 0)
    m.Equation(x[28] - x[57] - x[58] - x[59] - x[60] - x[61] - x[78] == 0)
    m.Equation(x[29] - x[62] - x[63] - x[64] - x[65] - x[66] - x[79] == 0)
    m.Equation(x[30] - x[67] - x[68] - x[69] - x[70] - x[71] - x[80] == 0)
    m.Equation(x[31] - x[72] - x[73] - x[74] - x[75] - x[76] - x[81] == 0)
    m.Equation(x[82] - x[77] - x[78] - x[79] - x[80] - x[81] == 0)
    m.Minimize(-(x[1]/(1 - x[0])))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
