"""wastepaper6

Set:          X2, MINLPLib
Application:  Waste paper treatment
Type:         MINLP, minimize
Solver size:  137 variables (90 integer), 54 equations, 1 slack
Model:        136 variables, 54 constraints (53 equalities), 168 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; nonlinear constraints; functions: powers
Reference:    0.0001263745072, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       wastepaper6.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0.1, lb=0.1, ub=0.9) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=10) for _ in range(36)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(84)]
    x += [m.Var(0, lb=0, ub=10) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    m.Equation(x[0]**0.29*x[7] - x[8] == 0)
    m.Equation(x[1]**0.13*x[10] - x[11] == 0)
    m.Equation(x[2]**0.06*x[13] - x[14] == 0)
    m.Equation(x[3]**0.15*x[16] - x[17] == 0)
    m.Equation(x[4]**0.2*x[19] - x[20] == 0)
    m.Equation(x[5]**0.17*x[22] - x[23] == 0)
    m.Equation(x[0]**0.74*x[25] - x[26] == 0)
    m.Equation(x[1]**0.79*x[28] - x[29] == 0)
    m.Equation(x[2]**0.71*x[31] - x[32] == 0)
    m.Equation(x[3]**0.8*x[34] - x[35] == 0)
    m.Equation(x[4]**0.7*x[37] - x[38] == 0)
    m.Equation(x[5]**0.85*x[40] - x[41] == 0)
    m.Equation(0.675*x[130] - x[7] + x[42]*x[6] + x[48]*x[8] + x[54]*x[9] + x[60]*x[11] + x[66]*x[12] + x[72]*x[14]
        + x[78]*x[15] + x[84]*x[17] + x[90]*x[18] + x[96]*x[20] + x[102]*x[21] + x[108]*x[23] == 0)
    m.Equation(0.675*x[131] - x[10] + x[43]*x[6] + x[49]*x[8] + x[55]*x[9] + x[61]*x[11] + x[67]*x[12] + x[73]*x[14]
        + x[79]*x[15] + x[85]*x[17] + x[91]*x[18] + x[97]*x[20] + x[103]*x[21] + x[109]*x[23] == 0)
    m.Equation(0.675*x[132] - x[13] + x[44]*x[6] + x[50]*x[8] + x[56]*x[9] + x[62]*x[11] + x[68]*x[12] + x[74]*x[14]
        + x[80]*x[15] + x[86]*x[17] + x[92]*x[18] + x[98]*x[20] + x[104]*x[21] + x[110]*x[23] == 0)
    m.Equation(0.675*x[133] - x[16] + x[45]*x[6] + x[51]*x[8] + x[57]*x[9] + x[63]*x[11] + x[69]*x[12] + x[75]*x[14]
        + x[81]*x[15] + x[87]*x[17] + x[93]*x[18] + x[99]*x[20] + x[105]*x[21] + x[111]*x[23] == 0)
    m.Equation(0.675*x[134] - x[19] + x[46]*x[6] + x[52]*x[8] + x[58]*x[9] + x[64]*x[11] + x[70]*x[12] + x[76]*x[14]
        + x[82]*x[15] + x[88]*x[17] + x[94]*x[18] + x[100]*x[20] + x[106]*x[21] + x[112]*x[23] == 0)
    m.Equation(0.675*x[135] - x[22] + x[47]*x[6] + x[53]*x[8] + x[59]*x[9] + x[65]*x[11] + x[71]*x[12] + x[77]*x[14]
        + x[83]*x[15] + x[89]*x[17] + x[95]*x[18] + x[101]*x[20] + x[107]*x[21] + x[113]*x[23] == 0)
    m.Equation(0.649*x[130] - x[25] + x[42]*x[24] + x[48]*x[26] + x[54]*x[27] + x[60]*x[29] + x[66]*x[30]
        + x[72]*x[32] + x[78]*x[33] + x[84]*x[35] + x[90]*x[36] + x[96]*x[38] + x[102]*x[39]
        + x[108]*x[41] == 0)
    m.Equation(0.649*x[131] - x[28] + x[43]*x[24] + x[49]*x[26] + x[55]*x[27] + x[61]*x[29] + x[67]*x[30]
        + x[73]*x[32] + x[79]*x[33] + x[85]*x[35] + x[91]*x[36] + x[97]*x[38] + x[103]*x[39]
        + x[109]*x[41] == 0)
    m.Equation(0.649*x[132] - x[31] + x[44]*x[24] + x[50]*x[26] + x[56]*x[27] + x[62]*x[29] + x[68]*x[30]
        + x[74]*x[32] + x[80]*x[33] + x[86]*x[35] + x[92]*x[36] + x[98]*x[38] + x[104]*x[39]
        + x[110]*x[41] == 0)
    m.Equation(0.649*x[133] - x[34] + x[45]*x[24] + x[51]*x[26] + x[57]*x[27] + x[63]*x[29] + x[69]*x[30]
        + x[75]*x[32] + x[81]*x[33] + x[87]*x[35] + x[93]*x[36] + x[99]*x[38] + x[105]*x[39]
        + x[111]*x[41] == 0)
    m.Equation(0.649*x[134] - x[37] + x[46]*x[24] + x[52]*x[26] + x[58]*x[27] + x[64]*x[29] + x[70]*x[30]
        + x[76]*x[32] + x[82]*x[33] + x[88]*x[35] + x[94]*x[36] + x[100]*x[38] + x[106]*x[39]
        + x[112]*x[41] == 0)
    m.Equation(0.649*x[135] - x[40] + x[47]*x[24] + x[53]*x[26] + x[59]*x[27] + x[65]*x[29] + x[71]*x[30]
        + x[77]*x[32] + x[83]*x[33] + x[89]*x[35] + x[95]*x[36] + x[101]*x[38] + x[107]*x[39]
        + x[113]*x[41] == 0)
    m.Equation(x[114]*x[6] - x[126] + x[115]*x[9] + x[116]*x[12] + x[117]*x[15] + x[118]*x[18] + x[119]*x[21] == 0)
    m.Equation(x[114]*x[24] - x[128] + x[115]*x[27] + x[116]*x[30] + x[117]*x[33] + x[118]*x[36] + x[119]*x[39] == 0)
    m.Equation(x[120]*x[8] - x[127] + x[121]*x[11] + x[122]*x[14] + x[123]*x[17] + x[124]*x[20] + x[125]*x[23] == 0)
    m.Equation(x[120]*x[26] - x[129] + x[121]*x[29] + x[122]*x[32] + x[123]*x[35] + x[124]*x[38] + x[125]*x[41] == 0)
    m.Equation(x[126] <= 0.0675)
    m.Equation(x[6] - x[7] + x[8] == 0)
    m.Equation(x[9] - x[10] + x[11] == 0)
    m.Equation(x[12] - x[13] + x[14] == 0)
    m.Equation(x[15] - x[16] + x[17] == 0)
    m.Equation(x[18] - x[19] + x[20] == 0)
    m.Equation(x[21] - x[22] + x[23] == 0)
    m.Equation(x[24] - x[25] + x[26] == 0)
    m.Equation(x[27] - x[28] + x[29] == 0)
    m.Equation(x[30] - x[31] + x[32] == 0)
    m.Equation(x[33] - x[34] + x[35] == 0)
    m.Equation(x[36] - x[37] + x[38] == 0)
    m.Equation(x[39] - x[40] + x[41] == 0)
    m.Equation(x[42] + x[43] + x[44] + x[45] + x[46] + x[47] + x[114] == 1)
    m.Equation(x[54] + x[55] + x[56] + x[57] + x[58] + x[59] + x[115] == 1)
    m.Equation(x[66] + x[67] + x[68] + x[69] + x[70] + x[71] + x[116] == 1)
    m.Equation(x[78] + x[79] + x[80] + x[81] + x[82] + x[83] + x[117] == 1)
    m.Equation(x[90] + x[91] + x[92] + x[93] + x[94] + x[95] + x[118] == 1)
    m.Equation(x[102] + x[103] + x[104] + x[105] + x[106] + x[107] + x[119] == 1)
    m.Equation(x[48] + x[49] + x[50] + x[51] + x[52] + x[53] + x[120] == 1)
    m.Equation(x[60] + x[61] + x[62] + x[63] + x[64] + x[65] + x[121] == 1)
    m.Equation(x[72] + x[73] + x[74] + x[75] + x[76] + x[77] + x[122] == 1)
    m.Equation(x[84] + x[85] + x[86] + x[87] + x[88] + x[89] + x[123] == 1)
    m.Equation(x[96] + x[97] + x[98] + x[99] + x[100] + x[101] + x[124] == 1)
    m.Equation(x[108] + x[109] + x[110] + x[111] + x[112] + x[113] + x[125] == 1)
    m.Equation(x[130] + x[131] + x[132] + x[133] + x[134] + x[135] == 1)
    m.Minimize(x[129])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
