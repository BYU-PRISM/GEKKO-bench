"""ex8_3_12

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  chemical reactor network design
Type:         NLP, minimize
Solver size:  120 variables (0 integer), 81 equations, 0 slacks
Model:        120 variables, 81 constraints (81 equalities), 117 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints; nonlinear constraints; functions:
              exp division
Reference:    -0.990594584854, local (Ipopt on the source file)
Checked:      model equals the source; same answer within the solver tolerance
Source:       ex8_3_12.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(50, lb=0, ub=1000) for _ in range(5)]
    x += [m.Var(0.2, lb=0, ub=10) for _ in range(20)]
    x += [m.Var(100, lb=0, ub=1000) for _ in range(5)]
    x += [m.Var(0.2, lb=0, ub=10) for _ in range(20)]
    x += [m.Var(50, lb=0, ub=1000) for _ in range(30)]
    x.append(m.Var(100, lb=0, ub=1000))
    x += [m.Var(0.2, lb=0, ub=10) for _ in range(4)]
    x += [m.Var(1, lb=0, ub=10000) for _ in range(5)]
    x += [m.Var(400, lb=300, ub=810) for _ in range(5)]
    x += [m.Var(0, lb=0, ub=10000) for _ in range(20)]
    x += [m.Var(50, lb=0, ub=1000) for _ in range(5)]
    m.Equation(x[5]*x[0] - x[115] - x[30]*x[50] - x[34]*x[55] - x[38]*x[60] - x[42]*x[65] - x[46]*x[70] == 0)
    m.Equation(x[6]*x[0] - x[31]*x[50] - x[35]*x[55] - x[39]*x[60] - x[43]*x[65] - x[47]*x[70] == 0)
    m.Equation(x[7]*x[0] - x[32]*x[50] - x[36]*x[55] - x[40]*x[60] - x[44]*x[65] - x[48]*x[70] == 0)
    m.Equation(x[8]*x[0] - x[33]*x[50] - x[37]*x[55] - x[41]*x[60] - x[45]*x[65] - x[49]*x[70] == 0)
    m.Equation(x[9]*x[1] - x[116] - x[30]*x[51] - x[34]*x[56] - x[38]*x[61] - x[42]*x[66] - x[46]*x[71] == 0)
    m.Equation(x[10]*x[1] - x[31]*x[51] - x[35]*x[56] - x[39]*x[61] - x[43]*x[66] - x[47]*x[71] == 0)
    m.Equation(x[11]*x[1] - x[32]*x[51] - x[36]*x[56] - x[40]*x[61] - x[44]*x[66] - x[48]*x[71] == 0)
    m.Equation(x[12]*x[1] - x[33]*x[51] - x[37]*x[56] - x[41]*x[61] - x[45]*x[66] - x[49]*x[71] == 0)
    m.Equation(x[13]*x[2] - x[117] - x[30]*x[52] - x[34]*x[57] - x[38]*x[62] - x[42]*x[67] - x[46]*x[72] == 0)
    m.Equation(x[14]*x[2] - x[31]*x[52] - x[35]*x[57] - x[39]*x[62] - x[43]*x[67] - x[47]*x[72] == 0)
    m.Equation(x[15]*x[2] - x[32]*x[52] - x[36]*x[57] - x[40]*x[62] - x[44]*x[67] - x[48]*x[72] == 0)
    m.Equation(x[16]*x[2] - x[33]*x[52] - x[37]*x[57] - x[41]*x[62] - x[45]*x[67] - x[49]*x[72] == 0)
    m.Equation(x[17]*x[3] - x[118] - x[30]*x[53] - x[34]*x[58] - x[38]*x[63] - x[42]*x[68] - x[46]*x[73] == 0)
    m.Equation(x[18]*x[3] - x[31]*x[53] - x[35]*x[58] - x[39]*x[63] - x[43]*x[68] - x[47]*x[73] == 0)
    m.Equation(x[19]*x[3] - x[32]*x[53] - x[36]*x[58] - x[40]*x[63] - x[44]*x[68] - x[48]*x[73] == 0)
    m.Equation(x[20]*x[3] - x[33]*x[53] - x[37]*x[58] - x[41]*x[63] - x[45]*x[68] - x[49]*x[73] == 0)
    m.Equation(x[21]*x[4] - x[119] - x[30]*x[54] - x[34]*x[59] - x[38]*x[64] - x[42]*x[69] - x[46]*x[74] == 0)
    m.Equation(x[22]*x[4] - x[31]*x[54] - x[35]*x[59] - x[39]*x[64] - x[43]*x[69] - x[47]*x[74] == 0)
    m.Equation(x[23]*x[4] - x[32]*x[54] - x[36]*x[59] - x[40]*x[64] - x[44]*x[69] - x[48]*x[74] == 0)
    m.Equation(x[24]*x[4] - x[33]*x[54] - x[37]*x[59] - x[41]*x[64] - x[45]*x[69] - x[49]*x[74] == 0)
    m.Equation(x[30]*x[25] - x[5]*x[0] - x[85]*(-x[95] - x[96]) == 0)
    m.Equation(x[31]*x[25] - x[6]*x[0] - x[85]*(x[95] - x[97]) == 0)
    m.Equation(x[32]*x[25] - x[7]*x[0] - x[85]*(x[96] + x[97] - x[98]) == 0)
    m.Equation(x[33]*x[25] - x[8]*x[0] - x[85]*x[98] == 0)
    m.Equation(x[34]*x[26] - x[9]*x[1] - x[86]*(-x[99] - x[100]) == 0)
    m.Equation(x[35]*x[26] - x[10]*x[1] - x[86]*(x[99] - x[101]) == 0)
    m.Equation(x[36]*x[26] - x[11]*x[1] - x[86]*(x[100] + x[101] - x[102]) == 0)
    m.Equation(x[37]*x[26] - x[12]*x[1] - x[86]*x[102] == 0)
    m.Equation(x[38]*x[27] - x[13]*x[2] - x[87]*(-x[103] - x[104]) == 0)
    m.Equation(x[39]*x[27] - x[14]*x[2] - x[87]*(x[103] - x[105]) == 0)
    m.Equation(x[40]*x[27] - x[15]*x[2] - x[87]*(x[104] + x[105] - x[106]) == 0)
    m.Equation(x[41]*x[27] - x[16]*x[2] - x[87]*x[106] == 0)
    m.Equation(x[42]*x[28] - x[17]*x[3] - x[88]*(-x[107] - x[108]) == 0)
    m.Equation(x[43]*x[28] - x[18]*x[3] - x[88]*(x[107] - x[109]) == 0)
    m.Equation(x[44]*x[28] - x[19]*x[3] - x[88]*(x[108] + x[109] - x[110]) == 0)
    m.Equation(x[45]*x[28] - x[20]*x[3] - x[88]*x[110] == 0)
    m.Equation(x[46]*x[29] - x[21]*x[4] - x[89]*(-x[111] - x[112]) == 0)
    m.Equation(x[47]*x[29] - x[22]*x[4] - x[89]*(x[111] - x[113]) == 0)
    m.Equation(x[48]*x[29] - x[23]*x[4] - x[89]*(x[112] + x[113] - x[114]) == 0)
    m.Equation(x[49]*x[29] - x[24]*x[4] - x[89]*x[114] == 0)
    m.Equation(x[95] - 20000000000000*(m.exp(-(19124.3080020131/x[90]))*x[30]) == 0)
    m.Equation(x[99] - 20000000000000*(m.exp(-(19124.3080020131/x[91]))*x[34]) == 0)
    m.Equation(x[103] - 20000000000000*(m.exp(-(19124.3080020131/x[92]))*x[38]) == 0)
    m.Equation(x[107] - 20000000000000*(m.exp(-(19124.3080020131/x[93]))*x[42]) == 0)
    m.Equation(x[111] - 20000000000000*(m.exp(-(19124.3080020131/x[94]))*x[46]) == 0)
    m.Equation(x[96] - 20000000000000*(m.exp(-(19124.3080020131/x[90]))*x[30]) == 0)
    m.Equation(x[100] - 20000000000000*(m.exp(-(19124.3080020131/x[91]))*x[34]) == 0)
    m.Equation(x[104] - 20000000000000*(m.exp(-(19124.3080020131/x[92]))*x[38]) == 0)
    m.Equation(x[108] - 20000000000000*(m.exp(-(19124.3080020131/x[93]))*x[42]) == 0)
    m.Equation(x[112] - 20000000000000*(m.exp(-(19124.3080020131/x[94]))*x[46]) == 0)
    m.Equation(x[97] - 8.15e+17*(m.exp(-(25163.5631605435/x[90]))*x[31]) == 0)
    m.Equation(x[101] - 8.15e+17*(m.exp(-(25163.5631605435/x[91]))*x[35]) == 0)
    m.Equation(x[105] - 8.15e+17*(m.exp(-(25163.5631605435/x[92]))*x[39]) == 0)
    m.Equation(x[109] - 8.15e+17*(m.exp(-(25163.5631605435/x[93]))*x[43]) == 0)
    m.Equation(x[113] - 8.15e+17*(m.exp(-(25163.5631605435/x[94]))*x[47]) == 0)
    m.Equation(x[98] - 210000*(m.exp(-(10065.4252642174/x[90]))*x[32]) == 0)
    m.Equation(x[102] - 210000*(m.exp(-(10065.4252642174/x[91]))*x[36]) == 0)
    m.Equation(x[106] - 210000*(m.exp(-(10065.4252642174/x[92]))*x[40]) == 0)
    m.Equation(x[110] - 210000*(m.exp(-(10065.4252642174/x[93]))*x[44]) == 0)
    m.Equation(x[114] - 210000*(m.exp(-(10065.4252642174/x[94]))*x[48]) == 0)
    m.Equation(x[80]*x[81] - x[75]*x[30] - x[76]*x[34] - x[77]*x[38] - x[78]*x[42] - x[79]*x[46] == 0)
    m.Equation(x[80]*x[82] - x[75]*x[31] - x[76]*x[35] - x[77]*x[39] - x[78]*x[43] - x[79]*x[47] == 0)
    m.Equation(x[80]*x[83] - x[75]*x[32] - x[76]*x[36] - x[77]*x[40] - x[78]*x[44] - x[79]*x[48] == 0)
    m.Equation(x[80]*x[84] - x[75]*x[33] - x[76]*x[37] - x[77]*x[41] - x[78]*x[45] - x[79]*x[49] == 0)
    m.Equation(-x[115] - x[116] - x[117] - x[118] - x[119] == -100)
    m.Equation(x[0] - x[50] - x[55] - x[60] - x[65] - x[70] - x[115] == 0)
    m.Equation(x[1] - x[51] - x[56] - x[61] - x[66] - x[71] - x[116] == 0)
    m.Equation(x[2] - x[52] - x[57] - x[62] - x[67] - x[72] - x[117] == 0)
    m.Equation(x[3] - x[53] - x[58] - x[63] - x[68] - x[73] - x[118] == 0)
    m.Equation(x[4] - x[54] - x[59] - x[64] - x[69] - x[74] - x[119] == 0)
    m.Equation(x[25] - x[0] == 0)
    m.Equation(x[26] - x[1] == 0)
    m.Equation(x[27] - x[2] == 0)
    m.Equation(x[28] - x[3] == 0)
    m.Equation(x[29] - x[4] == 0)
    m.Equation(x[25] - x[50] - x[51] - x[52] - x[53] - x[54] - x[75] == 0)
    m.Equation(x[26] - x[55] - x[56] - x[57] - x[58] - x[59] - x[76] == 0)
    m.Equation(x[27] - x[60] - x[61] - x[62] - x[63] - x[64] - x[77] == 0)
    m.Equation(x[28] - x[65] - x[66] - x[67] - x[68] - x[69] - x[78] == 0)
    m.Equation(x[29] - x[70] - x[71] - x[72] - x[73] - x[74] - x[79] == 0)
    m.Equation(x[80] - x[75] - x[76] - x[77] - x[78] - x[79] == 0)
    m.Minimize(-x[83])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
