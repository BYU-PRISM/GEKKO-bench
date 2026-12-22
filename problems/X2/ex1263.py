"""ex1263

Set:          X2, MINLPLib
Application:  Trim loss minimization problem
Type:         MINLP, minimize
Solver size:  127 variables (72 integer), 55 equations, 35 slacks
Model:        92 variables, 55 constraints (20 equalities), 208 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    19.6, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex1263.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=5) for _ in range(16)]
    x += [m.Var(0, lb=0, ub=30) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(72)]
    m.Equation(x[16]*x[0] + x[17]*x[1] + x[18]*x[2] + x[19]*x[3] >= 15)
    m.Equation(x[16]*x[4] + x[17]*x[5] + x[18]*x[6] + x[19]*x[7] >= 28)
    m.Equation(x[16]*x[8] + x[17]*x[9] + x[18]*x[10] + x[19]*x[11] >= 21)
    m.Equation(x[16]*x[12] + x[17]*x[13] + x[18]*x[14] + x[19]*x[15] >= 30)
    m.Equation(1750*x[68] - 290*x[0] - 315*x[4] - 350*x[8] - 455*x[12] <= 0)
    m.Equation(1750*x[69] - 290*x[1] - 315*x[5] - 350*x[9] - 455*x[13] <= 0)
    m.Equation(1750*x[70] - 290*x[2] - 315*x[6] - 350*x[10] - 455*x[14] <= 0)
    m.Equation(1750*x[71] - 290*x[3] - 315*x[7] - 350*x[11] - 455*x[15] <= 0)
    m.Equation(290*x[0] + 315*x[4] + 350*x[8] + 455*x[12] - 1850*x[68] <= 0)
    m.Equation(290*x[1] + 315*x[5] + 350*x[9] + 455*x[13] - 1850*x[69] <= 0)
    m.Equation(290*x[2] + 315*x[6] + 350*x[10] + 455*x[14] - 1850*x[70] <= 0)
    m.Equation(290*x[3] + 315*x[7] + 350*x[11] + 455*x[15] - 1850*x[71] <= 0)
    m.Equation(x[68] - x[0] - x[4] - x[8] - x[12] <= 0)
    m.Equation(x[69] - x[1] - x[5] - x[9] - x[13] <= 0)
    m.Equation(x[70] - x[2] - x[6] - x[10] - x[14] <= 0)
    m.Equation(x[71] - x[3] - x[7] - x[11] - x[15] <= 0)
    m.Equation(x[0] + x[4] + x[8] + x[12] - 5*x[68] <= 0)
    m.Equation(x[1] + x[5] + x[9] + x[13] - 5*x[69] <= 0)
    m.Equation(x[2] + x[6] + x[10] + x[14] - 5*x[70] <= 0)
    m.Equation(x[3] + x[7] + x[11] + x[15] - 5*x[71] <= 0)
    m.Equation(x[68] - x[16] <= 0)
    m.Equation(x[69] - x[17] <= 0)
    m.Equation(x[70] - x[18] <= 0)
    m.Equation(x[71] - x[19] <= 0)
    m.Equation(x[16] - 30*x[68] <= 0)
    m.Equation(x[17] - 30*x[69] <= 0)
    m.Equation(x[18] - 30*x[70] <= 0)
    m.Equation(x[19] - 30*x[71] <= 0)
    m.Equation(x[16] + x[17] + x[18] + x[19] >= 19)
    m.Equation(x[69] - x[68] <= 0)
    m.Equation(x[70] - x[69] <= 0)
    m.Equation(x[71] - x[70] <= 0)
    m.Equation(x[17] - x[16] <= 0)
    m.Equation(x[18] - x[17] <= 0)
    m.Equation(x[19] - x[18] <= 0)
    m.Equation(x[0] - x[20] - 2*x[21] - 4*x[22] == 0)
    m.Equation(x[1] - x[23] - 2*x[24] - 4*x[25] == 0)
    m.Equation(x[2] - x[26] - 2*x[27] - 4*x[28] == 0)
    m.Equation(x[3] - x[29] - 2*x[30] - 4*x[31] == 0)
    m.Equation(x[4] - x[32] - 2*x[33] - 4*x[34] == 0)
    m.Equation(x[5] - x[35] - 2*x[36] - 4*x[37] == 0)
    m.Equation(x[6] - x[38] - 2*x[39] - 4*x[40] == 0)
    m.Equation(x[7] - x[41] - 2*x[42] - 4*x[43] == 0)
    m.Equation(x[8] - x[44] - 2*x[45] - 4*x[46] == 0)
    m.Equation(x[9] - x[47] - 2*x[48] - 4*x[49] == 0)
    m.Equation(x[10] - x[50] - 2*x[51] - 4*x[52] == 0)
    m.Equation(x[11] - x[53] - 2*x[54] - 4*x[55] == 0)
    m.Equation(x[12] - x[56] - 2*x[57] - 4*x[58] == 0)
    m.Equation(x[13] - x[59] - 2*x[60] - 4*x[61] == 0)
    m.Equation(x[14] - x[62] - 2*x[63] - 4*x[64] == 0)
    m.Equation(x[15] - x[65] - 2*x[66] - 4*x[67] == 0)
    m.Equation(x[16] - x[72] - 2*x[73] - 4*x[74] - 8*x[75] - 16*x[76] == 0)
    m.Equation(x[17] - x[77] - 2*x[78] - 4*x[79] - 8*x[80] - 16*x[81] == 0)
    m.Equation(x[18] - x[82] - 2*x[83] - 4*x[84] - 8*x[85] - 16*x[86] == 0)
    m.Equation(x[19] - x[87] - 2*x[88] - 4*x[89] - 8*x[90] - 16*x[91] == 0)
    m.Minimize(x[16] + x[17] + x[18] + x[19] + 0.1*x[68] + 0.2*x[69] + 0.3*x[70] + 0.4*x[71])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
