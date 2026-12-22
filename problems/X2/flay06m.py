"""flay06m

Set:          X2, MINLPLib
Application:  Layout
Type:         MINLP, minimize
Solver size:  164 variables (60 integer), 93 equations, 78 slacks
Model:        86 variables, 93 constraints (15 equalities), 344 linear or quadratic nonzeros
Features:     convex; mixed binary; nonlinear constraints; functions: division
Reference:    66.93280212, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       flay06m.nl
Also in:      X3/flay06m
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
    x.append(m.Var(1, lb=1, ub=20))
    x += [m.Var(0, lb=0, ub=29) for _ in range(12)]
    x.append(m.Var(1, lb=1, ub=40))
    x.append(m.Var(1, lb=1, ub=50))
    x.append(m.Var(1, lb=1, ub=60))
    x.append(m.Var(1, lb=1, ub=35))
    x.append(m.Var(1, lb=1, ub=75))
    x.append(m.Var(1, lb=1, ub=20))
    x += [m.Var(0, lb=0, ub=30) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(60)]
    m.Equation(40/x[0] - x[18] <= 0)
    m.Equation(50/x[1] - x[19] <= 0)
    m.Equation(60/x[2] - x[20] <= 0)
    m.Equation(35/x[3] - x[21] <= 0)
    m.Equation(75/x[4] - x[22] <= 0)
    m.Equation(20/x[5] - x[23] <= 0)
    m.Equation(x[24] - x[6] - x[18] >= 0)
    m.Equation(x[24] - x[7] - x[19] >= 0)
    m.Equation(x[24] - x[8] - x[20] >= 0)
    m.Equation(x[24] - x[9] - x[21] >= 0)
    m.Equation(x[24] - x[10] - x[22] >= 0)
    m.Equation(x[24] - x[11] - x[23] >= 0)
    m.Equation(x[25] - x[0] - x[12] >= 0)
    m.Equation(x[25] - x[1] - x[13] >= 0)
    m.Equation(x[25] - x[2] - x[14] >= 0)
    m.Equation(x[25] - x[3] - x[15] >= 0)
    m.Equation(x[25] - x[4] - x[16] >= 0)
    m.Equation(x[25] - x[5] - x[17] >= 0)
    m.Equation(x[6] - x[7] + x[18] + 69*x[26] <= 69)
    m.Equation(x[6] - x[8] + x[18] + 69*x[27] <= 69)
    m.Equation(x[6] - x[9] + x[18] + 69*x[28] <= 69)
    m.Equation(x[6] - x[10] + x[18] + 69*x[29] <= 69)
    m.Equation(x[6] - x[11] + x[18] + 69*x[30] <= 69)
    m.Equation(x[7] - x[8] + x[19] + 79*x[31] <= 79)
    m.Equation(x[7] - x[9] + x[19] + 79*x[32] <= 79)
    m.Equation(x[7] - x[10] + x[19] + 79*x[33] <= 79)
    m.Equation(x[7] - x[11] + x[19] + 79*x[34] <= 79)
    m.Equation(x[8] - x[9] + x[20] + 89*x[35] <= 89)
    m.Equation(x[8] - x[10] + x[20] + 89*x[36] <= 89)
    m.Equation(x[8] - x[11] + x[20] + 89*x[37] <= 89)
    m.Equation(x[9] - x[10] + x[21] + 64*x[38] <= 64)
    m.Equation(x[9] - x[11] + x[21] + 64*x[39] <= 64)
    m.Equation(x[10] - x[11] + x[22] + 104*x[40] <= 104)
    m.Equation(x[7] - x[6] + x[19] + 79*x[41] <= 79)
    m.Equation(x[8] - x[6] + x[20] + 89*x[42] <= 89)
    m.Equation(x[9] - x[6] + x[21] + 64*x[43] <= 64)
    m.Equation(x[10] - x[6] + x[22] + 104*x[44] <= 104)
    m.Equation(x[11] - x[6] + x[23] + 49*x[45] <= 49)
    m.Equation(x[8] - x[7] + x[20] + 89*x[46] <= 89)
    m.Equation(x[9] - x[7] + x[21] + 64*x[47] <= 64)
    m.Equation(x[10] - x[7] + x[22] + 104*x[48] <= 104)
    m.Equation(x[11] - x[7] + x[23] + 49*x[49] <= 49)
    m.Equation(x[9] - x[8] + x[21] + 64*x[50] <= 64)
    m.Equation(x[10] - x[8] + x[22] + 104*x[51] <= 104)
    m.Equation(x[11] - x[8] + x[23] + 49*x[52] <= 49)
    m.Equation(x[10] - x[9] + x[22] + 104*x[53] <= 104)
    m.Equation(x[11] - x[9] + x[23] + 49*x[54] <= 49)
    m.Equation(x[11] - x[10] + x[23] + 49*x[55] <= 49)
    m.Equation(x[0] + x[12] - x[13] + 69*x[56] <= 69)
    m.Equation(x[0] + x[12] - x[14] + 69*x[57] <= 69)
    m.Equation(x[0] + x[12] - x[15] + 69*x[58] <= 69)
    m.Equation(x[0] + x[12] - x[16] + 69*x[59] <= 69)
    m.Equation(x[0] + x[12] - x[17] + 69*x[60] <= 69)
    m.Equation(x[1] + x[13] - x[14] + 79*x[61] <= 79)
    m.Equation(x[1] + x[13] - x[15] + 79*x[62] <= 79)
    m.Equation(x[1] + x[13] - x[16] + 79*x[63] <= 79)
    m.Equation(x[1] + x[13] - x[17] + 79*x[64] <= 79)
    m.Equation(x[2] + x[14] - x[15] + 89*x[65] <= 89)
    m.Equation(x[2] + x[14] - x[16] + 89*x[66] <= 89)
    m.Equation(x[2] + x[14] - x[17] + 89*x[67] <= 89)
    m.Equation(x[3] + x[15] - x[16] + 64*x[68] <= 64)
    m.Equation(x[3] + x[15] - x[17] + 64*x[69] <= 64)
    m.Equation(x[4] + x[16] - x[17] + 104*x[70] <= 104)
    m.Equation(x[1] - x[12] + x[13] + 79*x[71] <= 79)
    m.Equation(x[2] - x[12] + x[14] + 89*x[72] <= 89)
    m.Equation(x[3] - x[12] + x[15] + 64*x[73] <= 64)
    m.Equation(x[4] - x[12] + x[16] + 104*x[74] <= 104)
    m.Equation(x[5] - x[12] + x[17] + 49*x[75] <= 49)
    m.Equation(x[2] - x[13] + x[14] + 89*x[76] <= 89)
    m.Equation(x[3] - x[13] + x[15] + 64*x[77] <= 64)
    m.Equation(x[4] - x[13] + x[16] + 104*x[78] <= 104)
    m.Equation(x[5] - x[13] + x[17] + 49*x[79] <= 49)
    m.Equation(x[3] - x[14] + x[15] + 64*x[80] <= 64)
    m.Equation(x[4] - x[14] + x[16] + 104*x[81] <= 104)
    m.Equation(x[5] - x[14] + x[17] + 49*x[82] <= 49)
    m.Equation(x[4] - x[15] + x[16] + 104*x[83] <= 104)
    m.Equation(x[5] - x[15] + x[17] + 49*x[84] <= 49)
    m.Equation(x[5] - x[16] + x[17] + 49*x[85] <= 49)
    m.Equation(x[26] + x[41] + x[56] + x[71] == 1)
    m.Equation(x[27] + x[42] + x[57] + x[72] == 1)
    m.Equation(x[28] + x[43] + x[58] + x[73] == 1)
    m.Equation(x[29] + x[44] + x[59] + x[74] == 1)
    m.Equation(x[30] + x[45] + x[60] + x[75] == 1)
    m.Equation(x[31] + x[46] + x[61] + x[76] == 1)
    m.Equation(x[32] + x[47] + x[62] + x[77] == 1)
    m.Equation(x[33] + x[48] + x[63] + x[78] == 1)
    m.Equation(x[34] + x[49] + x[64] + x[79] == 1)
    m.Equation(x[35] + x[50] + x[65] + x[80] == 1)
    m.Equation(x[36] + x[51] + x[66] + x[81] == 1)
    m.Equation(x[37] + x[52] + x[67] + x[82] == 1)
    m.Equation(x[38] + x[53] + x[68] + x[83] == 1)
    m.Equation(x[39] + x[54] + x[69] + x[84] == 1)
    m.Equation(x[40] + x[55] + x[70] + x[85] == 1)
    m.Minimize(2*x[24] + 2*x[25])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
