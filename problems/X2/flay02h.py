"""flay02h

Set:          X2, MINLPLib
Application:  Layout
Type:         MINLP, minimize
Solver size:  88 variables (4 integer), 51 equations, 42 slacks
Model:        46 variables, 51 constraints (9 equalities), 136 linear or quadratic nonzeros
Features:     convex; mixed binary; nonlinear constraints; functions: division
Reference:    37.94733192, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       flay02h.nl
Also in:      X3/flay02h
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(1, lb=1, ub=40))
    x.append(m.Var(1, lb=1, ub=50))
    x += [m.Var(0, lb=0, ub=29) for _ in range(4)]
    x.append(m.Var(1, lb=1, ub=40))
    x.append(m.Var(1, lb=1, ub=50))
    x += [m.Var(0, lb=0, ub=30) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(32)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    m.Equation(40/x[0] - x[6] <= 0)
    m.Equation(50/x[1] - x[7] <= 0)
    m.Equation(x[8] - x[2] - x[6] >= 0)
    m.Equation(x[8] - x[3] - x[7] >= 0)
    m.Equation(x[9] - x[0] - x[4] >= 0)
    m.Equation(x[9] - x[1] - x[5] >= 0)
    m.Equation(x[2] - x[10] - x[11] - x[12] - x[13] == 0)
    m.Equation(x[3] - x[14] - x[15] - x[16] - x[17] == 0)
    m.Equation(x[4] - x[18] - x[19] - x[20] - x[21] == 0)
    m.Equation(x[5] - x[22] - x[23] - x[24] - x[25] == 0)
    m.Equation(x[6] - x[26] - x[27] - x[28] - x[29] == 0)
    m.Equation(x[7] - x[30] - x[31] - x[32] - x[33] == 0)
    m.Equation(x[0] - x[34] - x[35] - x[36] - x[37] == 0)
    m.Equation(x[1] - x[38] - x[39] - x[40] - x[41] == 0)
    m.Equation(x[10] - 29*x[42] <= 0)
    m.Equation(x[11] - 29*x[43] <= 0)
    m.Equation(x[12] - 29*x[44] <= 0)
    m.Equation(x[13] - 29*x[45] <= 0)
    m.Equation(x[14] - 29*x[42] <= 0)
    m.Equation(x[15] - 29*x[43] <= 0)
    m.Equation(x[16] - 29*x[44] <= 0)
    m.Equation(x[17] - 29*x[45] <= 0)
    m.Equation(x[18] - 29*x[42] <= 0)
    m.Equation(x[19] - 29*x[43] <= 0)
    m.Equation(x[20] - 29*x[44] <= 0)
    m.Equation(x[21] - 29*x[45] <= 0)
    m.Equation(x[22] - 29*x[42] <= 0)
    m.Equation(x[23] - 29*x[43] <= 0)
    m.Equation(x[24] - 29*x[44] <= 0)
    m.Equation(x[25] - 29*x[45] <= 0)
    m.Equation(x[26] - 40*x[42] <= 0)
    m.Equation(x[27] - 40*x[43] <= 0)
    m.Equation(x[28] - 40*x[44] <= 0)
    m.Equation(x[29] - 40*x[45] <= 0)
    m.Equation(x[30] - 40*x[42] <= 0)
    m.Equation(x[31] - 40*x[43] <= 0)
    m.Equation(x[32] - 40*x[44] <= 0)
    m.Equation(x[33] - 40*x[45] <= 0)
    m.Equation(x[34] - 40*x[42] <= 0)
    m.Equation(x[35] - 40*x[43] <= 0)
    m.Equation(x[36] - 40*x[44] <= 0)
    m.Equation(x[37] - 40*x[45] <= 0)
    m.Equation(x[38] - 40*x[42] <= 0)
    m.Equation(x[39] - 40*x[43] <= 0)
    m.Equation(x[40] - 40*x[44] <= 0)
    m.Equation(x[41] - 40*x[45] <= 0)
    m.Equation(x[10] - x[14] + x[26] <= 0)
    m.Equation(x[15] - x[11] + x[31] <= 0)
    m.Equation(x[20] - x[24] + x[36] <= 0)
    m.Equation(x[25] - x[21] + x[41] <= 0)
    m.Equation(x[42] + x[43] + x[44] + x[45] == 1)
    m.Minimize(2*x[8] + 2*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
