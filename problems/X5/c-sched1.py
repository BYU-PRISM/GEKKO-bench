"""c-sched1

Set:          X5, MacMINLP
Application:  application not documented by the source
Type:         MINLP, maximize
Solver size:  77 variables (60 integer), 16 equations, 4 slacks
Model:        73 variables, 16 constraints (12 equalities), 151 linear or quadratic nonzeros
Features:     convexity not established; mixed binary; functions: exp division
Reference:    30639.2578456, best known (Gekko with APOPT, feasible in the source model)
Checked:      model equals the source; feasible, better than the previous reference
Source:       c-sched1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=150) for _ in range(3)]
    x += [m.Var(1, lb=1, ub=20) for _ in range(3)]
    x.append(m.Var(100, lb=0))
    x += [m.Var(0, lb=0) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(60)]
    m.Equation(350*x[6] - 1300*x[0] + x[7] == 0)
    m.Equation(300*x[6] - 1000*x[1] + x[8] == 0)
    m.Equation(300*x[6] - 1100*x[2] + x[9] == 0)
    m.Equation(x[7] - 300*x[6] <= 0)
    m.Equation(x[8] - 300*x[6] <= 0)
    m.Equation(x[9] - 300*x[6] <= 0)
    m.Equation(x[3] - x[13] - 2*x[14] - 3*x[15] - 4*x[16] - 5*x[17] - 6*x[18] - 7*x[19] - 8*x[20] - 9*x[21] - 10*x[22]
        - 11*x[23] - 12*x[24] - 13*x[25] - 14*x[26] - 15*x[27] - 16*x[28] - 17*x[29] - 18*x[30] - 19*x[31]
        - 20*x[32] == 0)
    m.Equation(x[4] - x[33] - 2*x[34] - 3*x[35] - 4*x[36] - 5*x[37] - 6*x[38] - 7*x[39] - 8*x[40] - 9*x[41] - 10*x[42]
        - 11*x[43] - 12*x[44] - 13*x[45] - 14*x[46] - 15*x[47] - 16*x[48] - 17*x[49] - 18*x[50] - 19*x[51]
        - 20*x[52] == 0)
    m.Equation(x[5] - x[53] - 2*x[54] - 3*x[55] - 4*x[56] - 5*x[57] - 6*x[58] - 7*x[59] - 8*x[60] - 9*x[61] - 10*x[62]
        - 11*x[63] - 12*x[64] - 13*x[65] - 14*x[66] - 15*x[67] - 16*x[68] - 17*x[69] - 18*x[70] - 19*x[71]
        - 20*x[72] == 0)
    m.Equation(-x[13] - x[14] - x[15] - x[16] - x[17] - x[18] - x[19] - x[20] - x[21] - x[22] - x[23] - x[24] - x[25]
        - x[26] - x[27] - x[28] - x[29] - x[30] - x[31] - x[32] == -1)
    m.Equation(-x[33] - x[34] - x[35] - x[36] - x[37] - x[38] - x[39] - x[40] - x[41] - x[42] - x[43] - x[44] - x[45]
        - x[46] - x[47] - x[48] - x[49] - x[50] - x[51] - x[52] == -1)
    m.Equation(-x[53] - x[54] - x[55] - x[56] - x[57] - x[58] - x[59] - x[60] - x[61] - x[62] - x[63] - x[64] - x[65]
        - x[66] - x[67] - x[68] - x[69] - x[70] - x[71] - x[72] == -1)
    m.Equation(x[10] - x[0] - 2*x[3] == 0)
    m.Equation(x[11] - x[1] - 3*x[4] == 0)
    m.Equation(x[12] - x[2] - 3*x[5] == 0)
    m.Equation(x[10] - x[6] + x[11] + x[12] <= 0)
    m.Maximize((37440*x[0] - 100*x[3] + 416000*(x[3]*(1 - m.exp(-(0.1*x[0]/x[3])))))/x[6]
        + (9000*x[1] - 90*x[4] + 124615.38461538461*(x[4]*(1 - m.exp(-(0.13*x[1]/x[4])))))/x[6]
        + (15840*x[2] - 80*x[5] + 278666.6666666667*(x[5]*(1 - m.exp(-(0.09*x[2]/x[5])))))/x[6])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
