"""slay04m

Set:          X2, MINLPLib
Application:  Layout
Type:         MIQP, minimize
Solver size:  92 variables (24 integer), 54 equations, 48 slacks
Model:        44 variables, 54 constraints (6 equalities), 180 linear or quadratic nonzeros
Features:     convex; mixed binary
Reference:    9859.659708, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       slay04m.nl
Also in:      X1/slay04m, X3/slay04m
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(2.5, lb=2.5, ub=27.5))
    x.append(m.Var(3.5, lb=3.5, ub=26.5))
    x.append(m.Var(1.5, lb=1.5, ub=28.5))
    x.append(m.Var(1, lb=1, ub=29))
    x.append(m.Var(3, lb=3, ub=27))
    x.append(m.Var(2.5, lb=2.5, ub=27.5))
    x += [m.Var(1.5, lb=1.5, ub=28.5) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(12)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(24)]
    m.Equation(x[1] - x[0] + x[8] >= 0)
    m.Equation(x[2] - x[0] + x[9] >= 0)
    m.Equation(x[3] - x[0] + x[10] >= 0)
    m.Equation(x[2] - x[1] + x[11] >= 0)
    m.Equation(x[3] - x[1] + x[12] >= 0)
    m.Equation(x[3] - x[2] + x[13] >= 0)
    m.Equation(x[0] - x[1] + x[8] >= 0)
    m.Equation(x[0] - x[2] + x[9] >= 0)
    m.Equation(x[0] - x[3] + x[10] >= 0)
    m.Equation(x[1] - x[2] + x[11] >= 0)
    m.Equation(x[1] - x[3] + x[12] >= 0)
    m.Equation(x[2] - x[3] + x[13] >= 0)
    m.Equation(x[5] - x[4] + x[14] >= 0)
    m.Equation(x[6] - x[4] + x[15] >= 0)
    m.Equation(x[7] - x[4] + x[16] >= 0)
    m.Equation(x[6] - x[5] + x[17] >= 0)
    m.Equation(x[7] - x[5] + x[18] >= 0)
    m.Equation(x[7] - x[6] + x[19] >= 0)
    m.Equation(x[4] - x[5] + x[14] >= 0)
    m.Equation(x[4] - x[6] + x[15] >= 0)
    m.Equation(x[4] - x[7] + x[16] >= 0)
    m.Equation(x[5] - x[6] + x[17] >= 0)
    m.Equation(x[5] - x[7] + x[18] >= 0)
    m.Equation(x[6] - x[7] + x[19] >= 0)
    m.Equation(x[0] - x[1] + 30*x[20] <= 24)
    m.Equation(x[0] - x[2] + 30*x[21] <= 26)
    m.Equation(x[0] - x[3] + 30*x[22] <= 26.5)
    m.Equation(x[1] - x[2] + 30*x[23] <= 25)
    m.Equation(x[1] - x[3] + 30*x[24] <= 25.5)
    m.Equation(x[2] - x[3] + 30*x[25] <= 27.5)
    m.Equation(x[1] - x[0] + 30*x[26] <= 24)
    m.Equation(x[2] - x[0] + 30*x[27] <= 26)
    m.Equation(x[3] - x[0] + 30*x[28] <= 26.5)
    m.Equation(x[2] - x[1] + 30*x[29] <= 25)
    m.Equation(x[3] - x[1] + 30*x[30] <= 25.5)
    m.Equation(x[3] - x[2] + 30*x[31] <= 27.5)
    m.Equation(x[4] - x[5] + 30*x[32] <= 24.5)
    m.Equation(x[4] - x[6] + 30*x[33] <= 25.5)
    m.Equation(x[4] - x[7] + 30*x[34] <= 25.5)
    m.Equation(x[5] - x[6] + 30*x[35] <= 26)
    m.Equation(x[5] - x[7] + 30*x[36] <= 26)
    m.Equation(x[6] - x[7] + 30*x[37] <= 27)
    m.Equation(x[5] - x[4] + 30*x[38] <= 24.5)
    m.Equation(x[6] - x[4] + 30*x[39] <= 25.5)
    m.Equation(x[7] - x[4] + 30*x[40] <= 25.5)
    m.Equation(x[6] - x[5] + 30*x[41] <= 26)
    m.Equation(x[7] - x[5] + 30*x[42] <= 26)
    m.Equation(x[7] - x[6] + 30*x[43] <= 27)
    m.Equation(x[20] + x[26] + x[32] + x[38] == 1)
    m.Equation(x[21] + x[27] + x[33] + x[39] == 1)
    m.Equation(x[22] + x[28] + x[34] + x[40] == 1)
    m.Equation(x[23] + x[29] + x[35] + x[41] == 1)
    m.Equation(x[24] + x[30] + x[36] + x[42] == 1)
    m.Equation(x[25] + x[31] + x[37] + x[43] == 1)
    m.Minimize(300*x[8] + 240*x[9] + 210*x[10] + 100*x[11] + 150*x[12] + 120*x[13] + 300*x[14] + 240*x[15] + 210*x[16]
        + 100*x[17] + 150*x[18] + 120*x[19] + 150*((x[0] - 4)**2 + (x[4] - 10)**2)
        + 390*((x[1] - 10)**2 + (x[5] - 15)**2) + 240*((x[2] - 7)**2 + (x[6] - 9)**2)
        + 70*((x[3] - 3)**2 + (x[7] - 3)**2))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
