"""ortez

Set:          X2, MINLPLib
Application:  Farming
Type:         MINLP, minimize
Solver size:  136 variables (18 integer), 74 equations, 50 slacks
Model:        86 variables, 74 constraints (24 equalities), 214 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; nonlinear constraints; functions: powers; fixed
              variables
Reference:    -9532.039053, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ortez.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(254, lb=0, ub=254.001) for _ in range(3)]
    x += [m.Var(0, lb=0) for _ in range(27)]
    x.append(m.Param(254))
    x += [m.Var(254) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(18)]
    x += [m.Var(0) for _ in range(18)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(18)]
    m.Equation(x[33] + x[34] + x[35] - 6.353*(x[0]**0.172*x[21]) <= 0)
    m.Equation(x[36] + x[37] + x[38] - 6.353*(x[1]**0.172*x[22]) <= 0)
    m.Equation(x[39] + x[40] + x[41] - 6.353*(x[2]**0.172*x[23]) <= 0)
    m.Equation(x[42] + x[43] + x[44] - 0.32*(x[0]**0.617*x[24]) <= 0)
    m.Equation(x[45] + x[46] + x[47] - 0.32*(x[1]**0.617*x[25]) <= 0)
    m.Equation(x[48] + x[49] + x[50] - 0.32*(x[2]**0.617*x[26]) <= 0)
    m.Equation(x[30]*(1 - x[27]) - x[0] >= -0.001)
    m.Equation(x[31]*(1 - x[28]) - x[1] >= -0.001)
    m.Equation(x[32]*(1 - x[29]) - x[2] >= -0.001)
    m.Equation(x[51] - 81.9*(x[21]*x[3]) == 0)
    m.Equation(x[54] - 81.9*(x[22]*x[6]) == 0)
    m.Equation(x[57] - 81.9*(x[23]*x[9]) == 0)
    m.Equation(x[52] - 81.9*(x[21]*x[4]) == 0)
    m.Equation(x[55] - 81.9*(x[22]*x[7]) == 0)
    m.Equation(x[58] - 81.9*(x[23]*x[10]) == 0)
    m.Equation(x[53] - 54.6*(x[21]*x[5]) == 0)
    m.Equation(x[56] - 54.6*(x[22]*x[8]) == 0)
    m.Equation(x[59] - 54.6*(x[23]*x[11]) == 0)
    m.Equation(x[60] - 136.62*(x[21]*x[12]) == 0)
    m.Equation(x[63] - 136.62*(x[22]*x[15]) == 0)
    m.Equation(x[66] - 136.62*(x[23]*x[18]) == 0)
    m.Equation(x[61] - 136.62*(x[21]*x[13]) == 0)
    m.Equation(x[64] - 136.62*(x[22]*x[16]) == 0)
    m.Equation(x[67] - 136.62*(x[23]*x[19]) == 0)
    m.Equation(x[62] - 91.08*(x[21]*x[14]) == 0)
    m.Equation(x[65] - 91.08*(x[22]*x[17]) == 0)
    m.Equation(x[68] - 91.08*(x[23]*x[20]) == 0)
    m.Equation(x[78] + x[81] + x[84] <= 1)
    m.Equation(x[79] + x[82] + x[85] <= 1)
    m.Equation(x[80] + x[83] + x[86] <= 1)
    m.Equation(x[3] + x[4] + x[5] + x[12] + x[13] + x[14] == 1)
    m.Equation(x[6] + x[7] + x[8] + x[15] + x[16] + x[17] == 1)
    m.Equation(x[9] + x[10] + x[11] + x[18] + x[19] + x[20] == 1)
    m.Equation(x[31] - 3.16363636363636*x[3] - 3.16363636363636*x[4] - 3.16363636363636*x[5] - x[30]
        + 56.3636363636364*x[78] + 43.2*x[81] + 33.8181818181818*x[84] <= 0)
    m.Equation(x[32] - 3.16363636363636*x[6] - 3.16363636363636*x[7] - 3.16363636363636*x[8] - x[31]
        + 56.3636363636364*x[79] + 43.2*x[82] + 33.8181818181818*x[85] <= 0)
    m.Equation(x[33] + x[42] - 50*x[78] <= 0)
    m.Equation(x[36] + x[45] - 50*x[79] <= 0)
    m.Equation(x[39] + x[48] - 50*x[80] <= 0)
    m.Equation(x[34] + x[43] - 50*x[81] <= 0)
    m.Equation(x[37] + x[46] - 50*x[82] <= 0)
    m.Equation(x[40] + x[49] - 50*x[83] <= 0)
    m.Equation(x[35] + x[44] - 50*x[84] <= 0)
    m.Equation(x[38] + x[47] - 50*x[85] <= 0)
    m.Equation(x[41] + x[50] - 50*x[86] <= 0)
    m.Equation(x[3] + x[12] - x[78] <= 0)
    m.Equation(x[6] + x[15] - x[79] <= 0)
    m.Equation(x[9] + x[18] - x[80] <= 0)
    m.Equation(x[4] + x[13] - x[81] <= 0)
    m.Equation(x[7] + x[16] - x[82] <= 0)
    m.Equation(x[10] + x[19] - x[83] <= 0)
    m.Equation(x[5] + x[14] - x[84] <= 0)
    m.Equation(x[8] + x[17] - x[85] <= 0)
    m.Equation(x[11] + x[20] - x[86] <= 0)
    m.Equation(x[30] - 200*x[72] >= 0)
    m.Equation(x[31] - 200*x[73] >= 0)
    m.Equation(x[32] - 200*x[74] >= 0)
    m.Equation(x[30] - 200*x[75] >= 0)
    m.Equation(x[31] - 200*x[76] >= 0)
    m.Equation(x[32] - 200*x[77] >= 0)
    m.Equation(x[72] - x[21] >= 0)
    m.Equation(x[73] - x[22] >= 0)
    m.Equation(x[74] - x[23] >= 0)
    m.Equation(x[75] - x[24] >= 0)
    m.Equation(x[76] - x[25] >= 0)
    m.Equation(x[77] - x[26] >= 0)
    m.Equation(x[69] - x[27] == 0)
    m.Equation(x[70] - x[28] == 0)
    m.Equation(x[71] - x[29] == 0)
    m.Equation(x[30] + 508*x[69] >= 200)
    m.Equation(x[31] + 508*x[70] >= 200)
    m.Equation(x[32] + 508*x[71] >= 200)
    m.Equation(x[30] + 508*x[69] <= 708)
    m.Equation(x[31] + 508*x[70] <= 708)
    m.Equation(x[32] + 508*x[71] <= 708)
    m.Minimize(1.33333333333333*x[51] - 300.544*x[33] - 225.408*x[34] - 150.272*x[35] - 300.544*x[36] - 225.408*x[37]
        - 150.272*x[38] - 300.544*x[39] - 225.408*x[40] - 150.272*x[41] - 2.66666666666667*x[42] - 4*x[43]
        - 5.33333333333333*x[44] - 2.66666666666667*x[45] - 4*x[46] - 5.33333333333333*x[47]
        - 2.66666666666667*x[48] - 4*x[49] - 5.33333333333333*x[50] + x[52] + x[53]
        + 1.33333333333333*x[54] + x[55] + x[56] + 1.33333333333333*x[57] + x[58] + x[59]
        + 1.33333333333333*x[60] + x[61] + x[62] + 1.33333333333333*x[63] + x[64] + x[65]
        + 1.33333333333333*x[66] + x[67] + x[68])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
