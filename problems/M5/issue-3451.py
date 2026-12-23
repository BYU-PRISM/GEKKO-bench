"""issue-3451

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  52 variables (29 integer), 20 equations, 12 slacks
Model:        40 variables, 20 constraints (8 equalities), 263 linear or quadratic nonzeros
Features:     mixed binary and integer
Reference:    -135.865250363, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       issue-3451.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=4, integer=integer))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=9, integer=integer))
    x.append(m.Var(0, lb=0, ub=16, integer=integer))
    x.append(m.Var(0, lb=0, ub=12, integer=integer))
    x.append(m.Var(0, lb=0, ub=17, integer=integer))
    x.append(m.Var(0, lb=0, ub=19))
    x.append(m.Var(0, lb=0, ub=7))
    x.append(m.Var(0, lb=0, ub=7, integer=integer))
    x.append(m.Var(0, lb=0, ub=8, integer=integer))
    x.append(m.Var(0, lb=0, ub=2, integer=integer))
    x.append(m.Var(0, lb=0, ub=2))
    x.append(m.Var(0, lb=0, ub=17, integer=integer))
    x.append(m.Var(0, lb=0, ub=4, integer=integer))
    x.append(m.Var(0, lb=0, ub=14, integer=integer))
    x.append(m.Var(0, lb=0, ub=17, integer=integer))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=13, integer=integer))
    x.append(m.Var(0, lb=0, ub=8))
    x.append(m.Var(0, lb=0, ub=12))
    x.append(m.Var(0, lb=0, ub=7, integer=integer))
    x.append(m.Var(0, lb=0, ub=11))
    x.append(m.Var(0, lb=0, ub=6, integer=integer))
    x.append(m.Var(0, lb=0, ub=8, integer=integer))
    x.append(m.Var(0, lb=0, ub=14, integer=integer))
    x.append(m.Var(0, lb=0, ub=8, integer=integer))
    x.append(m.Var(0, lb=0, ub=7))
    x.append(m.Var(0, lb=0, ub=14, integer=integer))
    x.append(m.Var(0, lb=0, ub=2, integer=integer))
    x.append(m.Var(0, lb=0, ub=8, integer=integer))
    x.append(m.Var(0, lb=0, ub=4))
    x.append(m.Var(0, lb=0, ub=2))
    x.append(m.Var(0, lb=0, ub=15, integer=integer))
    x.append(m.Var(0, lb=0, ub=3))
    x.append(m.Var(0, lb=0, ub=7, integer=integer))
    x.append(m.Var(0, lb=0, ub=8))
    x.append(m.Var(0, lb=0, ub=3, integer=integer))
    x.append(m.Var(0, lb=0, ub=13, integer=integer))
    x.append(m.Var(0, lb=0, ub=6, integer=integer))
    m.Equation(2*x[15] - 8*x[0] - 6*x[3] - 9*x[12] - 2*x[13] - x[14] + 3*x[16] + 6*x[30] - 9*x[33] - x[35] - 8*x[38] >= 16)
    m.Equation(x[2] - 4*x[7] + 3*x[10] - 3*x[11] + 5*x[13] + 5*x[16] + 9*x[17] + 9*x[18] - x[23] + x[24] + 7*x[25]
        + 6*x[31] - 2*x[37] + 2*x[38] - 9*x[39] <= 257)
    m.Equation(4*x[4] - 9*x[0] - 5*x[2] - 5*x[5] - 9*x[7] + 4*x[8] - 4*x[15] + 2*x[17] + 9*x[20] - 2*x[21] + 4*x[25]
        - 5*x[30] == -79.56401615324899)
    m.Equation(9*x[9] - 3*x[4] - 3*x[7] + 4*x[10] - x[12] - 6*x[18] - 5*x[22] + 9*x[29] + 5*x[35] + x[36] - 4*x[38] == -119.66503469642078)
    m.Equation(4*x[3] - 2*x[0] - 6*x[1] + 7*x[6] - 7*x[11] + 5*x[12] + 9*x[13] + 8*x[15] - 8*x[19] + 2*x[20] - 6*x[24]
        - 5*x[37] - 5*x[39] <= 136)
    m.Equation(x[3] - 5*x[0] - 8*x[6] + 6*x[13] - 7*x[15] - 2*x[22] + 5*x[27] - 9*x[28] - 4*x[32] + 9*x[36] + 6*x[37]
        - x[38] == -47.33482948270992)
    m.Equation(3*x[6] - 9*x[4] + 3*x[9] - 7*x[17] + 2*x[19] - 7*x[23] + 2*x[24] + 6*x[26] + 9*x[34] == -50.39843086334182)
    m.Equation(5*x[0] - 3*x[5] - 5*x[8] + 8*x[9] + 2*x[12] + 8*x[18] + 8*x[21] + x[22] + x[23] + 7*x[25] - 2*x[29]
        + 2*x[30] - 5*x[33] + 4*x[37] >= 85.7823068802042)
    m.Equation(8*x[1] - 4*x[2] + 5*x[3] - 3*x[5] + 6*x[6] + 2*x[9] - 9*x[17] + 9*x[18] + 4*x[19] + 4*x[32] + 3*x[38] <= 228)
    m.Equation(9*x[0] + 6*x[9] - 2*x[11] + 6*x[15] + x[25] - 6*x[26] - 5*x[30] + 6*x[31] + 5*x[33] - 8*x[34] - 6*x[37]
        + 7*x[39] == 35.67052135984241)
    m.Equation(3*x[5] - x[9] - 2*x[11] + 6*x[17] + 3*x[25] - 8*x[31] + 8*x[35] - 4*x[36] - x[38] == -33.09179631635169)
    m.Equation(7*x[1] - 2*x[6] + x[9] - x[11] - 5*x[25] + 6*x[27] + 8*x[28] - 3*x[29] - 7*x[32] >= -51)
    m.Equation(5*x[11] + 4*x[12] + 8*x[19] - 5*x[21] + 5*x[23] + 9*x[25] + 7*x[29] + 9*x[30] + 6*x[33] - 5*x[35]
        + 5*x[36] + x[39] >= 192)
    m.Equation(5*x[5] - 4*x[0] + 2*x[6] - 4*x[8] - 2*x[13] - 7*x[17] + 9*x[18] + 5*x[20] + 6*x[22] - 4*x[31] - x[32]
        - 7*x[33] >= 142)
    m.Equation(x[12] - 8*x[2] - x[8] - 2*x[11] - 9*x[14] + x[21] - x[22] + 2*x[25] - 2*x[26] + x[29] + 4*x[37]
        + 2*x[39] <= -54.435386239591594)
    m.Equation(x[5] - 7*x[2] - 9*x[6] - 5*x[7] + 4*x[13] + 3*x[15] - 5*x[16] + 8*x[17] + 2*x[18] + 6*x[22] - 5*x[24]
        + x[25] + x[26] - 6*x[33] <= -172.97788360025527)
    m.Equation(8*x[0] - 4*x[3] - 2*x[13] - 6*x[21] + 2*x[33] - 5*x[36] + x[37] + 2*x[38] <= -36)
    m.Equation(7*x[6] - 8*x[2] - 9*x[8] - 5*x[13] + 5*x[22] - 3*x[28] + 8*x[30] - 6*x[34] + 7*x[39] == 29.202867840254626)
    m.Equation(4*x[14] - 8*x[0] - 4*x[2] - 8*x[4] + 3*x[18] - 8*x[22] - 5*x[30] + 6*x[34] - 3*x[36] + 4*x[37]
        + 5*x[38] >= -101)
    m.Equation(3*x[5] - x[9] - 2*x[11] + 6*x[17] + 3*x[25] - 8*x[31] + 7.999953843019238*x[35] - 4*x[36] - x[38] == -33.09179631635169)
    m.Minimize(10*x[1] - x[0] - x[2] + 6*x[3] + 9*x[4] - 5*x[5] + 2*x[6] + 6*x[7] - 3*x[8] - 1.00000914704803*x[9]
        + 6*x[10] + 10*x[11] - 3*x[12] - 5*x[13] - 2*x[14] - 4*x[15] + 10*x[16] - 4*x[17] - 9*x[18]
        + 5*x[19] + 7*x[20] + 10*x[21] - 7*x[22] - 7*x[23] - 8*x[24] - 9*x[25] - 6*x[26] - x[27] + 8*x[28]
        - 8*x[30] - 2*x[31] + 5*x[32] - 5*x[33] - 8*x[35] + 7*x[36] + 8*x[37] - 3*x[38] - 7*x[39] - 20.63096295964264)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
