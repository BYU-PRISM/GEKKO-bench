"""ex8_3_14

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  chemical reactor network design
Type:         NLP, minimize
Solver size:  110 variables (0 integer), 71 equations, 0 slacks
Model:        110 variables, 71 constraints (71 equalities), 117 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints; nonlinear constraints; functions:
              exp sqrt division powers
Reference:    -2.49771938086, local (Ipopt on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       ex8_3_14.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(7731, lb=0, ub=10000) for _ in range(5)]
    x += [m.Var(1, lb=0, ub=100) for _ in range(20)]
    x += [m.Var(7731, lb=0, ub=10000) for _ in range(5)]
    x += [m.Var(1, lb=0, ub=100) for _ in range(20)]
    x += [m.Var(7731, lb=0, ub=10000) for _ in range(31)]
    x += [m.Var(1, lb=0, ub=100) for _ in range(4)]
    x += [m.Var(1, lb=0, ub=50000) for _ in range(5)]
    x += [m.Var(1200, lb=300, ub=1200) for _ in range(5)]
    x += [m.Var(0, lb=0, ub=100000) for _ in range(10)]
    x += [m.Var(7731, lb=0, ub=10000) for _ in range(5)]
    m.Equation(x[5]*x[0] - 2.5*x[105] - x[30]*x[50] - x[34]*x[55] - x[38]*x[60] - x[42]*x[65] - x[46]*x[70] == 0)
    m.Equation(x[6]*x[0] - 3.46*x[105] - x[31]*x[50] - x[35]*x[55] - x[39]*x[60] - x[43]*x[65] - x[47]*x[70] == 0)
    m.Equation(x[7]*x[0] - x[32]*x[50] - x[36]*x[55] - x[40]*x[60] - x[44]*x[65] - x[48]*x[70] == 0)
    m.Equation(x[8]*x[0] - 26.05*x[105] - x[33]*x[50] - x[37]*x[55] - x[41]*x[60] - x[45]*x[65] - x[49]*x[70] == 0)
    m.Equation(x[9]*x[1] - 2.5*x[106] - x[30]*x[51] - x[34]*x[56] - x[38]*x[61] - x[42]*x[66] - x[46]*x[71] == 0)
    m.Equation(x[10]*x[1] - 3.46*x[106] - x[31]*x[51] - x[35]*x[56] - x[39]*x[61] - x[43]*x[66] - x[47]*x[71] == 0)
    m.Equation(x[11]*x[1] - x[32]*x[51] - x[36]*x[56] - x[40]*x[61] - x[44]*x[66] - x[48]*x[71] == 0)
    m.Equation(x[12]*x[1] - 26.05*x[106] - x[33]*x[51] - x[37]*x[56] - x[41]*x[61] - x[45]*x[66] - x[49]*x[71] == 0)
    m.Equation(x[13]*x[2] - 2.5*x[107] - x[30]*x[52] - x[34]*x[57] - x[38]*x[62] - x[42]*x[67] - x[46]*x[72] == 0)
    m.Equation(x[14]*x[2] - 3.46*x[107] - x[31]*x[52] - x[35]*x[57] - x[39]*x[62] - x[43]*x[67] - x[47]*x[72] == 0)
    m.Equation(x[15]*x[2] - x[32]*x[52] - x[36]*x[57] - x[40]*x[62] - x[44]*x[67] - x[48]*x[72] == 0)
    m.Equation(x[16]*x[2] - 26.05*x[107] - x[33]*x[52] - x[37]*x[57] - x[41]*x[62] - x[45]*x[67] - x[49]*x[72] == 0)
    m.Equation(x[17]*x[3] - 2.5*x[108] - x[30]*x[53] - x[34]*x[58] - x[38]*x[63] - x[42]*x[68] - x[46]*x[73] == 0)
    m.Equation(x[18]*x[3] - 3.46*x[108] - x[31]*x[53] - x[35]*x[58] - x[39]*x[63] - x[43]*x[68] - x[47]*x[73] == 0)
    m.Equation(x[19]*x[3] - x[32]*x[53] - x[36]*x[58] - x[40]*x[63] - x[44]*x[68] - x[48]*x[73] == 0)
    m.Equation(x[20]*x[3] - 26.05*x[108] - x[33]*x[53] - x[37]*x[58] - x[41]*x[63] - x[45]*x[68] - x[49]*x[73] == 0)
    m.Equation(x[21]*x[4] - 2.5*x[109] - x[30]*x[54] - x[34]*x[59] - x[38]*x[64] - x[42]*x[69] - x[46]*x[74] == 0)
    m.Equation(x[22]*x[4] - 3.46*x[109] - x[31]*x[54] - x[35]*x[59] - x[39]*x[64] - x[43]*x[69] - x[47]*x[74] == 0)
    m.Equation(x[23]*x[4] - x[32]*x[54] - x[36]*x[59] - x[40]*x[64] - x[44]*x[69] - x[48]*x[74] == 0)
    m.Equation(x[24]*x[4] - 26.05*x[109] - x[33]*x[54] - x[37]*x[59] - x[41]*x[64] - x[45]*x[69] - x[49]*x[74] == 0)
    m.Equation(x[30]*x[25] - x[5]*x[0] - x[85]*(x[96] - x[95]) == 0)
    m.Equation(x[31]*x[25] - x[6]*x[0] - x[85]*(0.5*x[96] - 0.5*x[95]) == 0)
    m.Equation(x[32]*x[25] - x[7]*x[0] - x[85]*(x[95] - x[96]) == 0)
    m.Equation(x[33]*x[25] - x[8]*x[0] == 0)
    m.Equation(x[34]*x[26] - x[9]*x[1] - x[86]*(x[98] - x[97]) == 0)
    m.Equation(x[35]*x[26] - x[10]*x[1] - x[86]*(0.5*x[98] - 0.5*x[97]) == 0)
    m.Equation(x[36]*x[26] - x[11]*x[1] - x[86]*(x[97] - x[98]) == 0)
    m.Equation(x[37]*x[26] - x[12]*x[1] == 0)
    m.Equation(x[38]*x[27] - x[13]*x[2] - x[87]*(x[100] - x[99]) == 0)
    m.Equation(x[39]*x[27] - x[14]*x[2] - x[87]*(0.5*x[100] - 0.5*x[99]) == 0)
    m.Equation(x[40]*x[27] - x[15]*x[2] - x[87]*(x[99] - x[100]) == 0)
    m.Equation(x[41]*x[27] - x[16]*x[2] == 0)
    m.Equation(x[42]*x[28] - x[17]*x[3] - x[88]*(x[102] - x[101]) == 0)
    m.Equation(x[43]*x[28] - x[18]*x[3] - x[88]*(0.5*x[102] - 0.5*x[101]) == 0)
    m.Equation(x[44]*x[28] - x[19]*x[3] - x[88]*(x[101] - x[102]) == 0)
    m.Equation(x[45]*x[28] - x[20]*x[3] == 0)
    m.Equation(x[46]*x[29] - x[21]*x[4] - x[89]*(x[104] - x[103]) == 0)
    m.Equation(x[47]*x[29] - x[22]*x[4] - x[89]*(0.5*x[104] - 0.5*x[103]) == 0)
    m.Equation(x[48]*x[29] - x[23]*x[4] - x[89]*(x[103] - x[104]) == 0)
    m.Equation(x[49]*x[29] - x[24]*x[4] == 0)
    m.Equation(x[95]
        + (-(628400000000*(m.exp(-(15500/x[90]))*m.sqrt(x[30])*x[31])))/(x[30] + x[31] + x[32] + x[33])**1.5 == 0)
    m.Equation(x[97]
        + (-(628400000000*(m.exp(-(15500/x[91]))*m.sqrt(x[34])*x[35])))/(x[34] + x[35] + x[36] + x[37])**1.5 == 0)
    m.Equation(x[99]
        + (-(628400000000*(m.exp(-(15500/x[92]))*m.sqrt(x[38])*x[39])))/(x[38] + x[39] + x[40] + x[41])**1.5 == 0)
    m.Equation(x[101]
        + (-(628400000000*(m.exp(-(15500/x[93]))*m.sqrt(x[42])*x[43])))/(x[42] + x[43] + x[44] + x[45])**1.5 == 0)
    m.Equation(x[103]
        + (-(628400000000*(m.exp(-(15500/x[94]))*m.sqrt(x[46])*x[47])))/(x[46] + x[47] + x[48] + x[49])**1.5 == 0)
    m.Equation(x[96]
        + (-(2.732e+16*(m.exp(-(26799.5/x[90]))*m.sqrt(x[31])*x[32])))/m.sqrt(x[30])/(x[30] + x[31] + x[32] + x[33]) == 0)
    m.Equation(x[98]
        + (-(2.732e+16*(m.exp(-(26799.5/x[91]))*m.sqrt(x[35])*x[36])))/m.sqrt(x[34])/(x[34] + x[35] + x[36] + x[37]) == 0)
    m.Equation(x[100]
        + (-(2.732e+16*(m.exp(-(26799.5/x[92]))*m.sqrt(x[39])*x[40])))/m.sqrt(x[38])/(x[38] + x[39] + x[40] + x[41]) == 0)
    m.Equation(x[102]
        + (-(2.732e+16*(m.exp(-(26799.5/x[93]))*m.sqrt(x[43])*x[44])))/m.sqrt(x[42])/(x[42] + x[43] + x[44] + x[45]) == 0)
    m.Equation(x[104]
        + (-(2.732e+16*(m.exp(-(26799.5/x[94]))*m.sqrt(x[47])*x[48])))/m.sqrt(x[46])/(x[46] + x[47] + x[48] + x[49]) == 0)
    m.Equation(x[80]*x[81] - x[75]*x[30] - x[76]*x[34] - x[77]*x[38] - x[78]*x[42] - x[79]*x[46] == 0)
    m.Equation(x[80]*x[82] - x[75]*x[31] - x[76]*x[35] - x[77]*x[39] - x[78]*x[43] - x[79]*x[47] == 0)
    m.Equation(x[80]*x[83] - x[75]*x[32] - x[76]*x[36] - x[77]*x[40] - x[78]*x[44] - x[79]*x[48] == 0)
    m.Equation(x[80]*x[84] - x[75]*x[33] - x[76]*x[37] - x[77]*x[41] - x[78]*x[45] - x[79]*x[49] == 0)
    m.Equation(-x[105] - x[106] - x[107] - x[108] - x[109] == -7731)
    m.Equation(x[0] - x[50] - x[55] - x[60] - x[65] - x[70] - x[105] == 0)
    m.Equation(x[1] - x[51] - x[56] - x[61] - x[66] - x[71] - x[106] == 0)
    m.Equation(x[2] - x[52] - x[57] - x[62] - x[67] - x[72] - x[107] == 0)
    m.Equation(x[3] - x[53] - x[58] - x[63] - x[68] - x[73] - x[108] == 0)
    m.Equation(x[4] - x[54] - x[59] - x[64] - x[69] - x[74] - x[109] == 0)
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
