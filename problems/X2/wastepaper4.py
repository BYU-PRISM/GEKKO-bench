"""wastepaper4

Set:          X2, MINLPLib
Application:  Waste paper treatment
Type:         MINLP, minimize
Solver size:  77 variables (44 integer), 38 equations, 1 slack
Model:        76 variables, 38 constraints (37 equalities), 98 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; nonlinear constraints; functions: powers
Reference:    0.003479162687, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       wastepaper4.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0.1, lb=0.1, ub=0.9) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=10) for _ in range(24)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(40)]
    x += [m.Var(0, lb=0, ub=10) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    m.Equation(x[0]**0.29*x[5] - x[6] == 0)
    m.Equation(x[1]**0.13*x[8] - x[9] == 0)
    m.Equation(x[2]**0.06*x[11] - x[12] == 0)
    m.Equation(x[3]**0.15*x[14] - x[15] == 0)
    m.Equation(x[0]**0.74*x[17] - x[18] == 0)
    m.Equation(x[1]**0.79*x[20] - x[21] == 0)
    m.Equation(x[2]**0.71*x[23] - x[24] == 0)
    m.Equation(x[3]**0.8*x[26] - x[27] == 0)
    m.Equation(0.675*x[72] - x[5] + x[28]*x[4] + x[32]*x[6] + x[36]*x[7] + x[40]*x[9] + x[44]*x[10] + x[48]*x[12]
        + x[52]*x[13] + x[56]*x[15] == 0)
    m.Equation(0.675*x[73] - x[8] + x[29]*x[4] + x[33]*x[6] + x[37]*x[7] + x[41]*x[9] + x[45]*x[10] + x[49]*x[12]
        + x[53]*x[13] + x[57]*x[15] == 0)
    m.Equation(0.675*x[74] - x[11] + x[30]*x[4] + x[34]*x[6] + x[38]*x[7] + x[42]*x[9] + x[46]*x[10] + x[50]*x[12]
        + x[54]*x[13] + x[58]*x[15] == 0)
    m.Equation(0.675*x[75] - x[14] + x[31]*x[4] + x[35]*x[6] + x[39]*x[7] + x[43]*x[9] + x[47]*x[10] + x[51]*x[12]
        + x[55]*x[13] + x[59]*x[15] == 0)
    m.Equation(0.649*x[72] - x[17] + x[28]*x[16] + x[32]*x[18] + x[36]*x[19] + x[40]*x[21] + x[44]*x[22] + x[48]*x[24]
        + x[52]*x[25] + x[56]*x[27] == 0)
    m.Equation(0.649*x[73] - x[20] + x[29]*x[16] + x[33]*x[18] + x[37]*x[19] + x[41]*x[21] + x[45]*x[22] + x[49]*x[24]
        + x[53]*x[25] + x[57]*x[27] == 0)
    m.Equation(0.649*x[74] - x[23] + x[30]*x[16] + x[34]*x[18] + x[38]*x[19] + x[42]*x[21] + x[46]*x[22] + x[50]*x[24]
        + x[54]*x[25] + x[58]*x[27] == 0)
    m.Equation(0.649*x[75] - x[26] + x[31]*x[16] + x[35]*x[18] + x[39]*x[19] + x[43]*x[21] + x[47]*x[22] + x[51]*x[24]
        + x[55]*x[25] + x[59]*x[27] == 0)
    m.Equation(x[60]*x[4] - x[68] + x[61]*x[7] + x[62]*x[10] + x[63]*x[13] == 0)
    m.Equation(x[60]*x[16] - x[70] + x[61]*x[19] + x[62]*x[22] + x[63]*x[25] == 0)
    m.Equation(x[64]*x[6] - x[69] + x[65]*x[9] + x[66]*x[12] + x[67]*x[15] == 0)
    m.Equation(x[64]*x[18] - x[71] + x[65]*x[21] + x[66]*x[24] + x[67]*x[27] == 0)
    m.Equation(x[68] <= 0.0675)
    m.Equation(x[4] - x[5] + x[6] == 0)
    m.Equation(x[7] - x[8] + x[9] == 0)
    m.Equation(x[10] - x[11] + x[12] == 0)
    m.Equation(x[13] - x[14] + x[15] == 0)
    m.Equation(x[16] - x[17] + x[18] == 0)
    m.Equation(x[19] - x[20] + x[21] == 0)
    m.Equation(x[22] - x[23] + x[24] == 0)
    m.Equation(x[25] - x[26] + x[27] == 0)
    m.Equation(x[28] + x[29] + x[30] + x[31] + x[60] == 1)
    m.Equation(x[36] + x[37] + x[38] + x[39] + x[61] == 1)
    m.Equation(x[44] + x[45] + x[46] + x[47] + x[62] == 1)
    m.Equation(x[52] + x[53] + x[54] + x[55] + x[63] == 1)
    m.Equation(x[32] + x[33] + x[34] + x[35] + x[64] == 1)
    m.Equation(x[40] + x[41] + x[42] + x[43] + x[65] == 1)
    m.Equation(x[48] + x[49] + x[50] + x[51] + x[66] == 1)
    m.Equation(x[56] + x[57] + x[58] + x[59] + x[67] == 1)
    m.Equation(x[72] + x[73] + x[74] + x[75] == 1)
    m.Minimize(x[71])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
