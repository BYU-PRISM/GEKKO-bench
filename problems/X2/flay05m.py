"""flay05m

Set:          X2, MINLPLib
Application:  Layout
Type:         MINLP, minimize
Solver size:  117 variables (40 integer), 65 equations, 55 slacks
Model:        62 variables, 65 constraints (10 equalities), 237 linear or quadratic nonzeros
Features:     convex; mixed binary; nonlinear constraints; functions: division
Reference:    64.49806199, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       flay05m.nl
Also in:      X3/flay05m
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(1, lb=1, ub=40))
    x.append(m.Var(1, lb=1, ub=50))
    x.append(m.Var(1, lb=1, ub=60))
    x.append(m.Var(1, lb=1, ub=35))
    x.append(m.Var(1, lb=1, ub=75))
    x += [m.Var(0, lb=0, ub=29) for _ in range(10)]
    x.append(m.Var(1, lb=1, ub=40))
    x.append(m.Var(1, lb=1, ub=50))
    x.append(m.Var(1, lb=1, ub=60))
    x.append(m.Var(1, lb=1, ub=35))
    x.append(m.Var(1, lb=1, ub=75))
    x += [m.Var(0, lb=0, ub=30) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(40)]
    m.Equation(40/x[0] - x[15] <= 0)
    m.Equation(50/x[1] - x[16] <= 0)
    m.Equation(60/x[2] - x[17] <= 0)
    m.Equation(35/x[3] - x[18] <= 0)
    m.Equation(75/x[4] - x[19] <= 0)
    m.Equation(x[20] - x[5] - x[15] >= 0)
    m.Equation(x[20] - x[6] - x[16] >= 0)
    m.Equation(x[20] - x[7] - x[17] >= 0)
    m.Equation(x[20] - x[8] - x[18] >= 0)
    m.Equation(x[20] - x[9] - x[19] >= 0)
    m.Equation(x[21] - x[0] - x[10] >= 0)
    m.Equation(x[21] - x[1] - x[11] >= 0)
    m.Equation(x[21] - x[2] - x[12] >= 0)
    m.Equation(x[21] - x[3] - x[13] >= 0)
    m.Equation(x[21] - x[4] - x[14] >= 0)
    m.Equation(x[5] - x[6] + x[15] + 69*x[22] <= 69)
    m.Equation(x[5] - x[7] + x[15] + 69*x[23] <= 69)
    m.Equation(x[5] - x[8] + x[15] + 69*x[24] <= 69)
    m.Equation(x[5] - x[9] + x[15] + 69*x[25] <= 69)
    m.Equation(x[6] - x[7] + x[16] + 79*x[26] <= 79)
    m.Equation(x[6] - x[8] + x[16] + 79*x[27] <= 79)
    m.Equation(x[6] - x[9] + x[16] + 79*x[28] <= 79)
    m.Equation(x[7] - x[8] + x[17] + 89*x[29] <= 89)
    m.Equation(x[7] - x[9] + x[17] + 89*x[30] <= 89)
    m.Equation(x[8] - x[9] + x[18] + 64*x[31] <= 64)
    m.Equation(x[6] - x[5] + x[16] + 79*x[32] <= 79)
    m.Equation(x[7] - x[5] + x[17] + 89*x[33] <= 89)
    m.Equation(x[8] - x[5] + x[18] + 64*x[34] <= 64)
    m.Equation(x[9] - x[5] + x[19] + 104*x[35] <= 104)
    m.Equation(x[7] - x[6] + x[17] + 89*x[36] <= 89)
    m.Equation(x[8] - x[6] + x[18] + 64*x[37] <= 64)
    m.Equation(x[9] - x[6] + x[19] + 104*x[38] <= 104)
    m.Equation(x[8] - x[7] + x[18] + 64*x[39] <= 64)
    m.Equation(x[9] - x[7] + x[19] + 104*x[40] <= 104)
    m.Equation(x[9] - x[8] + x[19] + 104*x[41] <= 104)
    m.Equation(x[0] + x[10] - x[11] + 69*x[42] <= 69)
    m.Equation(x[0] + x[10] - x[12] + 69*x[43] <= 69)
    m.Equation(x[0] + x[10] - x[13] + 69*x[44] <= 69)
    m.Equation(x[0] + x[10] - x[14] + 69*x[45] <= 69)
    m.Equation(x[1] + x[11] - x[12] + 79*x[46] <= 79)
    m.Equation(x[1] + x[11] - x[13] + 79*x[47] <= 79)
    m.Equation(x[1] + x[11] - x[14] + 79*x[48] <= 79)
    m.Equation(x[2] + x[12] - x[13] + 89*x[49] <= 89)
    m.Equation(x[2] + x[12] - x[14] + 89*x[50] <= 89)
    m.Equation(x[3] + x[13] - x[14] + 64*x[51] <= 64)
    m.Equation(x[1] - x[10] + x[11] + 79*x[52] <= 79)
    m.Equation(x[2] - x[10] + x[12] + 89*x[53] <= 89)
    m.Equation(x[3] - x[10] + x[13] + 64*x[54] <= 64)
    m.Equation(x[4] - x[10] + x[14] + 104*x[55] <= 104)
    m.Equation(x[2] - x[11] + x[12] + 89*x[56] <= 89)
    m.Equation(x[3] - x[11] + x[13] + 64*x[57] <= 64)
    m.Equation(x[4] - x[11] + x[14] + 104*x[58] <= 104)
    m.Equation(x[3] - x[12] + x[13] + 64*x[59] <= 64)
    m.Equation(x[4] - x[12] + x[14] + 104*x[60] <= 104)
    m.Equation(x[4] - x[13] + x[14] + 104*x[61] <= 104)
    m.Equation(x[22] + x[32] + x[42] + x[52] == 1)
    m.Equation(x[23] + x[33] + x[43] + x[53] == 1)
    m.Equation(x[24] + x[34] + x[44] + x[54] == 1)
    m.Equation(x[25] + x[35] + x[45] + x[55] == 1)
    m.Equation(x[26] + x[36] + x[46] + x[56] == 1)
    m.Equation(x[27] + x[37] + x[47] + x[57] == 1)
    m.Equation(x[28] + x[38] + x[48] + x[58] == 1)
    m.Equation(x[29] + x[39] + x[49] + x[59] == 1)
    m.Equation(x[30] + x[40] + x[50] + x[60] == 1)
    m.Equation(x[31] + x[41] + x[51] + x[61] == 1)
    m.Minimize(2*x[20] + 2*x[21])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
