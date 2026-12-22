"""wastepaper5

Set:          X2, MINLPLib
Application:  Waste paper treatment
Type:         MINLP, minimize
Solver size:  105 variables (65 integer), 46 equations, 1 slack
Model:        104 variables, 46 constraints (45 equalities), 131 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; nonlinear constraints; functions: powers
Reference:    0.0008212036779, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       wastepaper5.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0.1, lb=0.1, ub=0.9) for _ in range(5)]
    x += [m.Var(0, lb=0, ub=10) for _ in range(30)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(60)]
    x += [m.Var(0, lb=0, ub=10) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    m.Equation(x[0]**0.29*x[6] - x[7] == 0)
    m.Equation(x[1]**0.13*x[9] - x[10] == 0)
    m.Equation(x[2]**0.06*x[12] - x[13] == 0)
    m.Equation(x[3]**0.15*x[15] - x[16] == 0)
    m.Equation(x[4]**0.2*x[18] - x[19] == 0)
    m.Equation(x[0]**0.74*x[21] - x[22] == 0)
    m.Equation(x[1]**0.79*x[24] - x[25] == 0)
    m.Equation(x[2]**0.71*x[27] - x[28] == 0)
    m.Equation(x[3]**0.8*x[30] - x[31] == 0)
    m.Equation(x[4]**0.7*x[33] - x[34] == 0)
    m.Equation(0.675*x[99] - x[6] + x[35]*x[5] + x[40]*x[7] + x[45]*x[8] + x[50]*x[10] + x[55]*x[11] + x[60]*x[13]
        + x[65]*x[14] + x[70]*x[16] + x[75]*x[17] + x[80]*x[19] == 0)
    m.Equation(0.675*x[100] - x[9] + x[36]*x[5] + x[41]*x[7] + x[46]*x[8] + x[51]*x[10] + x[56]*x[11] + x[61]*x[13]
        + x[66]*x[14] + x[71]*x[16] + x[76]*x[17] + x[81]*x[19] == 0)
    m.Equation(0.675*x[101] - x[12] + x[37]*x[5] + x[42]*x[7] + x[47]*x[8] + x[52]*x[10] + x[57]*x[11] + x[62]*x[13]
        + x[67]*x[14] + x[72]*x[16] + x[77]*x[17] + x[82]*x[19] == 0)
    m.Equation(0.675*x[102] - x[15] + x[38]*x[5] + x[43]*x[7] + x[48]*x[8] + x[53]*x[10] + x[58]*x[11] + x[63]*x[13]
        + x[68]*x[14] + x[73]*x[16] + x[78]*x[17] + x[83]*x[19] == 0)
    m.Equation(0.675*x[103] - x[18] + x[39]*x[5] + x[44]*x[7] + x[49]*x[8] + x[54]*x[10] + x[59]*x[11] + x[64]*x[13]
        + x[69]*x[14] + x[74]*x[16] + x[79]*x[17] + x[84]*x[19] == 0)
    m.Equation(0.649*x[99] - x[21] + x[35]*x[20] + x[40]*x[22] + x[45]*x[23] + x[50]*x[25] + x[55]*x[26] + x[60]*x[28]
        + x[65]*x[29] + x[70]*x[31] + x[75]*x[32] + x[80]*x[34] == 0)
    m.Equation(0.649*x[100] - x[24] + x[36]*x[20] + x[41]*x[22] + x[46]*x[23] + x[51]*x[25] + x[56]*x[26]
        + x[61]*x[28] + x[66]*x[29] + x[71]*x[31] + x[76]*x[32] + x[81]*x[34] == 0)
    m.Equation(0.649*x[101] - x[27] + x[37]*x[20] + x[42]*x[22] + x[47]*x[23] + x[52]*x[25] + x[57]*x[26]
        + x[62]*x[28] + x[67]*x[29] + x[72]*x[31] + x[77]*x[32] + x[82]*x[34] == 0)
    m.Equation(0.649*x[102] - x[30] + x[38]*x[20] + x[43]*x[22] + x[48]*x[23] + x[53]*x[25] + x[58]*x[26]
        + x[63]*x[28] + x[68]*x[29] + x[73]*x[31] + x[78]*x[32] + x[83]*x[34] == 0)
    m.Equation(0.649*x[103] - x[33] + x[39]*x[20] + x[44]*x[22] + x[49]*x[23] + x[54]*x[25] + x[59]*x[26]
        + x[64]*x[28] + x[69]*x[29] + x[74]*x[31] + x[79]*x[32] + x[84]*x[34] == 0)
    m.Equation(x[85]*x[5] - x[95] + x[86]*x[8] + x[87]*x[11] + x[88]*x[14] + x[89]*x[17] == 0)
    m.Equation(x[85]*x[20] - x[97] + x[86]*x[23] + x[87]*x[26] + x[88]*x[29] + x[89]*x[32] == 0)
    m.Equation(x[90]*x[7] - x[96] + x[91]*x[10] + x[92]*x[13] + x[93]*x[16] + x[94]*x[19] == 0)
    m.Equation(x[90]*x[22] - x[98] + x[91]*x[25] + x[92]*x[28] + x[93]*x[31] + x[94]*x[34] == 0)
    m.Equation(x[95] <= 0.0675)
    m.Equation(x[5] - x[6] + x[7] == 0)
    m.Equation(x[8] - x[9] + x[10] == 0)
    m.Equation(x[11] - x[12] + x[13] == 0)
    m.Equation(x[14] - x[15] + x[16] == 0)
    m.Equation(x[17] - x[18] + x[19] == 0)
    m.Equation(x[20] - x[21] + x[22] == 0)
    m.Equation(x[23] - x[24] + x[25] == 0)
    m.Equation(x[26] - x[27] + x[28] == 0)
    m.Equation(x[29] - x[30] + x[31] == 0)
    m.Equation(x[32] - x[33] + x[34] == 0)
    m.Equation(x[35] + x[36] + x[37] + x[38] + x[39] + x[85] == 1)
    m.Equation(x[45] + x[46] + x[47] + x[48] + x[49] + x[86] == 1)
    m.Equation(x[55] + x[56] + x[57] + x[58] + x[59] + x[87] == 1)
    m.Equation(x[65] + x[66] + x[67] + x[68] + x[69] + x[88] == 1)
    m.Equation(x[75] + x[76] + x[77] + x[78] + x[79] + x[89] == 1)
    m.Equation(x[40] + x[41] + x[42] + x[43] + x[44] + x[90] == 1)
    m.Equation(x[50] + x[51] + x[52] + x[53] + x[54] + x[91] == 1)
    m.Equation(x[60] + x[61] + x[62] + x[63] + x[64] + x[92] == 1)
    m.Equation(x[70] + x[71] + x[72] + x[73] + x[74] + x[93] == 1)
    m.Equation(x[80] + x[81] + x[82] + x[83] + x[84] + x[94] == 1)
    m.Equation(x[99] + x[100] + x[101] + x[102] + x[103] == 1)
    m.Minimize(x[98])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
