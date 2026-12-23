"""optmass

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  constrained optimal control problem adapted from Gawande and Dunn The problem is that of a
              particle of unit mass moving on a frictionless plane under the action of a
Type:         NLP, minimize
Solver size:  77 variables (0 integer), 55 equations, 11 slacks
Model:        66 variables, 55 constraints (44 equalities), 148 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -0.189542511635, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       optmass.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(66)]
    m.Equation(x[0]**2 + x[11]**2 <= 1)
    m.Equation(x[1]**2 + x[12]**2 <= 1)
    m.Equation(x[2]**2 + x[13]**2 <= 1)
    m.Equation(x[3]**2 + x[14]**2 <= 1)
    m.Equation(x[4]**2 + x[15]**2 <= 1)
    m.Equation(x[5]**2 + x[16]**2 <= 1)
    m.Equation(x[6]**2 + x[17]**2 <= 1)
    m.Equation(x[7]**2 + x[18]**2 <= 1)
    m.Equation(x[8]**2 + x[19]**2 <= 1)
    m.Equation(x[9]**2 + x[20]**2 <= 1)
    m.Equation(x[10]**2 + x[21]**2 <= 1)
    m.Equation(x[26] - 0.005*x[0] == 0.001)
    m.Equation(x[36] - 0.005*x[11] == 0)
    m.Equation(x[27] - 0.005*x[1] - x[26] - 0.1*x[46] == 0)
    m.Equation(x[37] - 0.005*x[12] - x[36] - 0.1*x[56] == 0)
    m.Equation(x[28] - 0.005*x[2] - x[27] - 0.1*x[47] == 0)
    m.Equation(x[38] - 0.005*x[13] - x[37] - 0.1*x[57] == 0)
    m.Equation(x[29] - 0.005*x[3] - x[28] - 0.1*x[48] == 0)
    m.Equation(x[39] - 0.005*x[14] - x[38] - 0.1*x[58] == 0)
    m.Equation(x[30] - 0.005*x[4] - x[29] - 0.1*x[49] == 0)
    m.Equation(x[40] - 0.005*x[15] - x[39] - 0.1*x[59] == 0)
    m.Equation(x[31] - 0.005*x[5] - x[30] - 0.1*x[50] == 0)
    m.Equation(x[41] - 0.005*x[16] - x[40] - 0.1*x[60] == 0)
    m.Equation(x[32] - 0.005*x[6] - x[31] - 0.1*x[51] == 0)
    m.Equation(x[42] - 0.005*x[17] - x[41] - 0.1*x[61] == 0)
    m.Equation(x[33] - 0.005*x[7] - x[32] - 0.1*x[52] == 0)
    m.Equation(x[43] - 0.005*x[18] - x[42] - 0.1*x[62] == 0)
    m.Equation(x[34] - 0.005*x[8] - x[33] - 0.1*x[53] == 0)
    m.Equation(x[44] - 0.005*x[19] - x[43] - 0.1*x[63] == 0)
    m.Equation(x[35] - 0.005*x[9] - x[34] - 0.1*x[54] == 0)
    m.Equation(x[45] - 0.005*x[20] - x[44] - 0.1*x[64] == 0)
    m.Equation(x[22] - 0.005*x[10] - x[35] - 0.1*x[55] == 0)
    m.Equation(x[23] - 0.005*x[21] - x[45] - 0.1*x[65] == 0)
    m.Equation(x[46] - 0.1*x[0] == 0.01)
    m.Equation(x[56] - 0.1*x[11] == 0)
    m.Equation(x[47] - 0.1*x[1] - x[46] == 0)
    m.Equation(x[57] - 0.1*x[12] - x[56] == 0)
    m.Equation(x[48] - 0.1*x[2] - x[47] == 0)
    m.Equation(x[58] - 0.1*x[13] - x[57] == 0)
    m.Equation(x[49] - 0.1*x[3] - x[48] == 0)
    m.Equation(x[59] - 0.1*x[14] - x[58] == 0)
    m.Equation(x[50] - 0.1*x[4] - x[49] == 0)
    m.Equation(x[60] - 0.1*x[15] - x[59] == 0)
    m.Equation(x[51] - 0.1*x[5] - x[50] == 0)
    m.Equation(x[61] - 0.1*x[16] - x[60] == 0)
    m.Equation(x[52] - 0.1*x[6] - x[51] == 0)
    m.Equation(x[62] - 0.1*x[17] - x[61] == 0)
    m.Equation(x[53] - 0.1*x[7] - x[52] == 0)
    m.Equation(x[63] - 0.1*x[18] - x[62] == 0)
    m.Equation(x[54] - 0.1*x[8] - x[53] == 0)
    m.Equation(x[64] - 0.1*x[19] - x[63] == 0)
    m.Equation(x[55] - 0.1*x[9] - x[54] == 0)
    m.Equation(x[65] - 0.1*x[20] - x[64] == 0)
    m.Equation(x[24] - 0.1*x[10] - x[55] == 0)
    m.Equation(x[25] - 0.1*x[21] - x[65] == 0)
    m.Minimize(0.335*x[24]**2 + 0.335*x[25]**2 - x[22]**2 - x[23]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
