"""csched1

Set:          X2, MINLPLib
Application:  Cyclic Scheduling of Continuous Parallel Units
Type:         MINLP, minimize
Solver size:  87 variables (63 integer), 23 equations, 10 slacks
Model:        77 variables, 23 constraints (13 equalities), 167 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; nonlinear constraints; functions: exp division
Reference:    -30639.25785, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       csched1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(3)]
    x += [m.Var(1, lb=0.01, ub=20) for _ in range(3)]
    x.append(m.Var(100, lb=0))
    x.append(m.Var(0))
    x += [m.Var(0, lb=0) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(63)]
    m.Equation(100*x[3] - x[6]*x[7] - (416000 - 416000*m.exp(-(0.1*x[0]/x[3])))*x[3] - 37440*x[0]
        - (124615.384615385 - 124615.384615385*m.exp(-(0.13*x[1]/x[4])))*x[4] - 9000*x[1] + 90*x[4]
        - (278666.666666667 - 278666.666666667*m.exp(-(0.09*x[2]/x[5])))*x[5] - 15840*x[2] + 80*x[5] == 0)
    m.Equation(350*x[6] - 1300*x[0] + x[8] == 0)
    m.Equation(300*x[6] - 1000*x[1] + x[9] == 0)
    m.Equation(300*x[6] - 1100*x[2] + x[10] == 0)
    m.Equation(x[8] - 300*x[6] <= 0)
    m.Equation(x[9] - 300*x[6] <= 0)
    m.Equation(x[10] - 300*x[6] <= 0)
    m.Equation(x[3] - 0.01*x[14] - x[15] - 2*x[16] - 3*x[17] - 4*x[18] - 5*x[19] - 6*x[20] - 7*x[21] - 8*x[22]
        - 9*x[23] - 10*x[24] - 11*x[25] - 12*x[26] - 13*x[27] - 14*x[28] - 15*x[29] - 16*x[30] - 17*x[31]
        - 18*x[32] - 19*x[33] - 20*x[34] == 0)
    m.Equation(x[4] - 0.01*x[35] - x[36] - 2*x[37] - 3*x[38] - 4*x[39] - 5*x[40] - 6*x[41] - 7*x[42] - 8*x[43]
        - 9*x[44] - 10*x[45] - 11*x[46] - 12*x[47] - 13*x[48] - 14*x[49] - 15*x[50] - 16*x[51] - 17*x[52]
        - 18*x[53] - 19*x[54] - 20*x[55] == 0)
    m.Equation(x[5] - 0.01*x[56] - x[57] - 2*x[58] - 3*x[59] - 4*x[60] - 5*x[61] - 6*x[62] - 7*x[63] - 8*x[64]
        - 9*x[65] - 10*x[66] - 11*x[67] - 12*x[68] - 13*x[69] - 14*x[70] - 15*x[71] - 16*x[72] - 17*x[73]
        - 18*x[74] - 19*x[75] - 20*x[76] == 0)
    m.Equation(-x[14] - x[15] - x[16] - x[17] - x[18] - x[19] - x[20] - x[21] - x[22] - x[23] - x[24] - x[25] - x[26]
        - x[27] - x[28] - x[29] - x[30] - x[31] - x[32] - x[33] - x[34] == -1)
    m.Equation(-x[35] - x[36] - x[37] - x[38] - x[39] - x[40] - x[41] - x[42] - x[43] - x[44] - x[45] - x[46] - x[47]
        - x[48] - x[49] - x[50] - x[51] - x[52] - x[53] - x[54] - x[55] == -1)
    m.Equation(-x[56] - x[57] - x[58] - x[59] - x[60] - x[61] - x[62] - x[63] - x[64] - x[65] - x[66] - x[67] - x[68]
        - x[69] - x[70] - x[71] - x[72] - x[73] - x[74] - x[75] - x[76] == -1)
    m.Equation(x[11] - x[0] - 2*x[3] == 0)
    m.Equation(x[12] - x[1] - 3*x[4] == 0)
    m.Equation(x[13] - x[2] - 3*x[5] == 0)
    m.Equation(x[11] - x[6] + x[12] + x[13] <= 0)
    m.Equation(x[0] + 150*x[14] <= 150)
    m.Equation(x[1] + 150*x[35] <= 150)
    m.Equation(x[2] + 150*x[56] <= 150)
    m.Equation(x[3] >= 1)
    m.Equation(x[4] >= 1)
    m.Equation(x[5] >= 1)
    m.Minimize(x[7])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
