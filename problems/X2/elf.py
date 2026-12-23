"""elf

Set:          X2, MINLPLib
Application:  pseudo components properties
Type:         MINLP, minimize
Solver size:  86 variables (24 integer), 38 equations, 32 slacks
Model:        54 variables, 38 constraints (6 equalities), 147 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    0.1916666667, best known (MINLPLib metadata)
Checked:      model equals the source; not solved in the time limit
Source:       elf.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(30)]
    x += [m.Var(0.33, lb=0, ub=1, integer=integer) for _ in range(23)]
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    m.Equation(x[6] - 100*x[30] - (8 - x[0])**2 >= -100)
    m.Equation(x[7] - 100*x[31] - (8 - x[1])**2 >= -100)
    m.Equation(x[8] - 100*x[32] - (8 - x[2])**2 >= -100)
    m.Equation(x[9] - 100*x[33] - (8.5 - x[0])**2 >= -100)
    m.Equation(x[10] - 100*x[34] - (8.5 - x[1])**2 >= -100)
    m.Equation(x[11] - 100*x[35] - (8.5 - x[2])**2 >= -100)
    m.Equation(x[12] - 100*x[36] - (8.3 - x[0])**2 >= -100)
    m.Equation(x[13] - 100*x[37] - (8.3 - x[1])**2 >= -100)
    m.Equation(x[14] - 100*x[38] - (8.3 - x[2])**2 >= -100)
    m.Equation(x[15] - 100*x[39] - (8.7 - x[0])**2 >= -100)
    m.Equation(x[16] - 100*x[40] - (8.7 - x[1])**2 >= -100)
    m.Equation(x[17] - 100*x[41] - (8.7 - x[2])**2 >= -100)
    m.Equation(x[18] - 100*x[42] - (8.6 - x[0])**2 >= -100)
    m.Equation(x[19] - 100*x[43] - (8.6 - x[1])**2 >= -100)
    m.Equation(x[20] - 100*x[44] - (8.6 - x[2])**2 >= -100)
    m.Equation(x[21] - 100*x[45] - (9 - x[0])**2 >= -100)
    m.Equation(x[22] - 100*x[46] - (9 - x[1])**2 >= -100)
    m.Equation(x[23] - 100*x[47] - (9 - x[2])**2 >= -100)
    m.Equation(x[24] - 100*x[48] - (9.2 - x[0])**2 >= -100)
    m.Equation(x[25] - 100*x[49] - (9.2 - x[1])**2 >= -100)
    m.Equation(x[26] - 100*x[50] - (9.2 - x[2])**2 >= -100)
    m.Equation(x[27] - 100*x[51] - (9.5 - x[0])**2 >= -100)
    m.Equation(x[28] - 100*x[52] - (9.5 - x[1])**2 >= -100)
    m.Equation(x[29] - 100*x[53] - (9.5 - x[2])**2 >= -100)
    m.Equation(x[3]*x[0] - 8*x[30] - 8.5*x[33] - 8.3*x[36] - 8.7*x[39] - 8.6*x[42] - 9*x[45] - 9.2*x[48] - 9.5*x[51] == 0)
    m.Equation(x[4]*x[1] - 8*x[31] - 8.5*x[34] - 8.3*x[37] - 8.7*x[40] - 8.6*x[43] - 9*x[46] - 9.2*x[49] - 9.5*x[52] == 0)
    m.Equation(x[5]*x[2] - 8*x[32] - 8.5*x[35] - 8.3*x[38] - 8.7*x[41] - 8.6*x[44] - 9*x[47] - 9.2*x[50] - 9.5*x[53] == 0)
    m.Equation(x[30] + x[31] + x[32] >= 1)
    m.Equation(x[33] + x[34] + x[35] >= 1)
    m.Equation(x[36] + x[37] + x[38] >= 1)
    m.Equation(x[39] + x[40] + x[41] >= 1)
    m.Equation(x[42] + x[43] + x[44] >= 1)
    m.Equation(x[45] + x[46] + x[47] >= 1)
    m.Equation(x[48] + x[49] + x[50] >= 1)
    m.Equation(x[51] + x[52] + x[53] >= 1)
    m.Equation(x[3] - x[30] - x[33] - x[36] - x[39] - x[42] - x[45] - x[48] - x[51] == 0)
    m.Equation(x[4] - x[31] - x[34] - x[37] - x[40] - x[43] - x[46] - x[49] - x[52] == 0)
    m.Equation(x[5] - x[32] - x[35] - x[38] - x[41] - x[44] - x[47] - x[50] - x[53] == 0)
    m.Minimize(x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13] + x[14] + x[15] + x[16] + x[17] + x[18]
        + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
