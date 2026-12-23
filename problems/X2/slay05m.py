"""slay05m

Set:          X2, MINLPLib
Application:  Layout
Type:         MIQP, minimize
Solver size:  150 variables (40 integer), 90 equations, 80 slacks
Model:        70 variables, 90 constraints (10 equalities), 300 linear or quadratic nonzeros
Features:     convex; mixed binary
Reference:    22664.67865, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       slay05m.nl
Also in:      X1/slay05m, X3/slay05m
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
    x.append(m.Var(2, lb=2, ub=28))
    x.append(m.Var(3, lb=3, ub=27))
    x.append(m.Var(2.5, lb=2.5, ub=27.5))
    x += [m.Var(1.5, lb=1.5, ub=28.5) for _ in range(2)]
    x.append(m.Var(2, lb=2, ub=28))
    x += [m.Var(0, lb=0) for _ in range(20)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(40)]
    m.Equation(x[1] - x[0] + x[10] >= 0)
    m.Equation(x[2] - x[0] + x[11] >= 0)
    m.Equation(x[3] - x[0] + x[12] >= 0)
    m.Equation(x[4] - x[0] + x[13] >= 0)
    m.Equation(x[2] - x[1] + x[14] >= 0)
    m.Equation(x[3] - x[1] + x[15] >= 0)
    m.Equation(x[4] - x[1] + x[16] >= 0)
    m.Equation(x[3] - x[2] + x[17] >= 0)
    m.Equation(x[4] - x[2] + x[18] >= 0)
    m.Equation(x[4] - x[3] + x[19] >= 0)
    m.Equation(x[0] - x[1] + x[10] >= 0)
    m.Equation(x[0] - x[2] + x[11] >= 0)
    m.Equation(x[0] - x[3] + x[12] >= 0)
    m.Equation(x[0] - x[4] + x[13] >= 0)
    m.Equation(x[1] - x[2] + x[14] >= 0)
    m.Equation(x[1] - x[3] + x[15] >= 0)
    m.Equation(x[1] - x[4] + x[16] >= 0)
    m.Equation(x[2] - x[3] + x[17] >= 0)
    m.Equation(x[2] - x[4] + x[18] >= 0)
    m.Equation(x[3] - x[4] + x[19] >= 0)
    m.Equation(x[6] - x[5] + x[20] >= 0)
    m.Equation(x[7] - x[5] + x[21] >= 0)
    m.Equation(x[8] - x[5] + x[22] >= 0)
    m.Equation(x[9] - x[5] + x[23] >= 0)
    m.Equation(x[7] - x[6] + x[24] >= 0)
    m.Equation(x[8] - x[6] + x[25] >= 0)
    m.Equation(x[9] - x[6] + x[26] >= 0)
    m.Equation(x[8] - x[7] + x[27] >= 0)
    m.Equation(x[9] - x[7] + x[28] >= 0)
    m.Equation(x[9] - x[8] + x[29] >= 0)
    m.Equation(x[5] - x[6] + x[20] >= 0)
    m.Equation(x[5] - x[7] + x[21] >= 0)
    m.Equation(x[5] - x[8] + x[22] >= 0)
    m.Equation(x[5] - x[9] + x[23] >= 0)
    m.Equation(x[6] - x[7] + x[24] >= 0)
    m.Equation(x[6] - x[8] + x[25] >= 0)
    m.Equation(x[6] - x[9] + x[26] >= 0)
    m.Equation(x[7] - x[8] + x[27] >= 0)
    m.Equation(x[7] - x[9] + x[28] >= 0)
    m.Equation(x[8] - x[9] + x[29] >= 0)
    m.Equation(x[0] - x[1] + 30*x[30] <= 24)
    m.Equation(x[0] - x[2] + 30*x[31] <= 26)
    m.Equation(x[0] - x[3] + 30*x[32] <= 26.5)
    m.Equation(x[0] - x[4] + 30*x[33] <= 25.5)
    m.Equation(x[1] - x[2] + 30*x[34] <= 25)
    m.Equation(x[1] - x[3] + 30*x[35] <= 25.5)
    m.Equation(x[1] - x[4] + 30*x[36] <= 24.5)
    m.Equation(x[2] - x[3] + 30*x[37] <= 27.5)
    m.Equation(x[2] - x[4] + 30*x[38] <= 26.5)
    m.Equation(x[3] - x[4] + 30*x[39] <= 27)
    m.Equation(x[1] - x[0] + 30*x[40] <= 24)
    m.Equation(x[2] - x[0] + 30*x[41] <= 26)
    m.Equation(x[3] - x[0] + 30*x[42] <= 26.5)
    m.Equation(x[4] - x[0] + 30*x[43] <= 25.5)
    m.Equation(x[2] - x[1] + 30*x[44] <= 25)
    m.Equation(x[3] - x[1] + 30*x[45] <= 25.5)
    m.Equation(x[4] - x[1] + 30*x[46] <= 24.5)
    m.Equation(x[3] - x[2] + 30*x[47] <= 27.5)
    m.Equation(x[4] - x[2] + 30*x[48] <= 26.5)
    m.Equation(x[4] - x[3] + 30*x[49] <= 27)
    m.Equation(x[5] - x[6] + 30*x[50] <= 24.5)
    m.Equation(x[5] - x[7] + 30*x[51] <= 25.5)
    m.Equation(x[5] - x[8] + 30*x[52] <= 25.5)
    m.Equation(x[5] - x[9] + 30*x[53] <= 25)
    m.Equation(x[6] - x[7] + 30*x[54] <= 26)
    m.Equation(x[6] - x[8] + 30*x[55] <= 26)
    m.Equation(x[6] - x[9] + 30*x[56] <= 25.5)
    m.Equation(x[7] - x[8] + 30*x[57] <= 27)
    m.Equation(x[7] - x[9] + 30*x[58] <= 26.5)
    m.Equation(x[8] - x[9] + 30*x[59] <= 26.5)
    m.Equation(x[6] - x[5] + 30*x[60] <= 24.5)
    m.Equation(x[7] - x[5] + 30*x[61] <= 25.5)
    m.Equation(x[8] - x[5] + 30*x[62] <= 25.5)
    m.Equation(x[9] - x[5] + 30*x[63] <= 25)
    m.Equation(x[7] - x[6] + 30*x[64] <= 26)
    m.Equation(x[8] - x[6] + 30*x[65] <= 26)
    m.Equation(x[9] - x[6] + 30*x[66] <= 25.5)
    m.Equation(x[8] - x[7] + 30*x[67] <= 27)
    m.Equation(x[9] - x[7] + 30*x[68] <= 26.5)
    m.Equation(x[9] - x[8] + 30*x[69] <= 26.5)
    m.Equation(x[30] + x[40] + x[50] + x[60] == 1)
    m.Equation(x[31] + x[41] + x[51] + x[61] == 1)
    m.Equation(x[32] + x[42] + x[52] + x[62] == 1)
    m.Equation(x[33] + x[43] + x[53] + x[63] == 1)
    m.Equation(x[34] + x[44] + x[54] + x[64] == 1)
    m.Equation(x[35] + x[45] + x[55] + x[65] == 1)
    m.Equation(x[36] + x[46] + x[56] + x[66] == 1)
    m.Equation(x[37] + x[47] + x[57] + x[67] == 1)
    m.Equation(x[38] + x[48] + x[58] + x[68] == 1)
    m.Equation(x[39] + x[49] + x[59] + x[69] == 1)
    m.Minimize(300*x[10] + 240*x[11] + 210*x[12] + 140*x[13] + 100*x[14] + 150*x[15] + 220*x[16] + 120*x[17]
        + 300*x[18] + 100*x[19] + 300*x[20] + 240*x[21] + 210*x[22] + 140*x[23] + 100*x[24] + 150*x[25]
        + 220*x[26] + 120*x[27] + 300*x[28] + 100*x[29] + 150*((x[0] - 4)**2 + (x[5] - 10)**2)
        + 390*((x[1] - 10)**2 + (x[6] - 15)**2) + 240*((x[2] - 7)**2 + (x[7] - 9)**2)
        + 70*((x[3] - 3)**2 + (x[8] - 3)**2) + 165*((x[4] - 20)**2 + (x[9] - 17)**2))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
