"""syn05m02m

Set:          X2, MINLPLib
Application:  Synthesis of processing system
Type:         MINLP, maximize
Solver size:  151 variables (20 integer), 101 equations, 91 slacks
Model:        60 variables, 101 constraints (10 equalities), 257 linear or quadratic nonzeros
Features:     convex; mixed binary; nonlinear constraints; functions: log
Reference:    3032.735386, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       syn05m02m.nl
Also in:      X3/syn05m02m
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=40) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(14)]
    x += [m.Var(0, lb=0, ub=30) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(6)]
    x += [m.Var(0) for _ in range(10)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(20)]
    m.Equation(x[8] + x[40] - m.log(x[0] + 1) <= 1)
    m.Equation(x[9] + x[41] - m.log(x[1] + 1) <= 1)
    m.Equation(x[10] + x[42] - 1.2*m.log(x[2] + 1) <= 1)
    m.Equation(x[11] + x[43] - 1.2*m.log(x[3] + 1) <= 1)
    m.Equation(x[26] + x[46] - 1.5*m.log(x[4] + 1) <= 1)
    m.Equation(x[27] + x[47] - 1.5*m.log(x[5] + 1) <= 1)
    m.Equation(x[6] - x[0] - x[2] == 0)
    m.Equation(x[7] - x[1] - x[3] == 0)
    m.Equation(x[12] - x[8] - x[10] == 0)
    m.Equation(x[13] - x[9] - x[11] == 0)
    m.Equation(x[12] - x[14] - x[16] == 0)
    m.Equation(x[13] - x[15] - x[17] == 0)
    m.Equation(x[16] - x[4] - x[18] - x[20] == 0)
    m.Equation(x[17] - x[5] - x[19] - x[21] == 0)
    m.Equation(x[0] - 40*x[40] <= 0)
    m.Equation(x[1] - 40*x[41] <= 0)
    m.Equation(x[8] - 3.71357206670431*x[40] <= 0)
    m.Equation(x[9] - 3.71357206670431*x[41] <= 0)
    m.Equation(x[2] - 40*x[42] <= 0)
    m.Equation(x[3] - 40*x[43] <= 0)
    m.Equation(x[10] - 4.45628648004517*x[42] <= 0)
    m.Equation(x[11] - 4.45628648004517*x[43] <= 0)
    m.Equation(x[24] - 0.75*x[18] + x[44] <= 1)
    m.Equation(x[25] - 0.75*x[19] + x[45] <= 1)
    m.Equation(x[24] - 0.75*x[18] - x[44] >= -1)
    m.Equation(x[25] - 0.75*x[19] - x[45] >= -1)
    m.Equation(x[18] - 4.45628648004517*x[44] <= 0)
    m.Equation(x[19] - 4.45628648004517*x[45] <= 0)
    m.Equation(x[24] - 3.34221486003388*x[44] <= 0)
    m.Equation(x[25] - 3.34221486003388*x[45] <= 0)
    m.Equation(x[4] - 4.45628648004517*x[46] <= 0)
    m.Equation(x[5] - 4.45628648004517*x[47] <= 0)
    m.Equation(x[26] - 2.54515263975353*x[46] <= 0)
    m.Equation(x[27] - 2.54515263975353*x[47] <= 0)
    m.Equation(x[28] - x[20] + x[48] <= 1)
    m.Equation(x[29] - x[21] + x[49] <= 1)
    m.Equation(x[28] - x[20] - x[48] >= -1)
    m.Equation(x[29] - x[21] - x[49] >= -1)
    m.Equation(x[28] - 0.5*x[22] + x[48] <= 1)
    m.Equation(x[29] - 0.5*x[23] + x[49] <= 1)
    m.Equation(x[28] - 0.5*x[22] - x[48] >= -1)
    m.Equation(x[29] - 0.5*x[23] - x[49] >= -1)
    m.Equation(x[20] - 4.45628648004517*x[48] <= 0)
    m.Equation(x[21] - 4.45628648004517*x[49] <= 0)
    m.Equation(x[22] - 30*x[48] <= 0)
    m.Equation(x[23] - 30*x[49] <= 0)
    m.Equation(x[28] - 15*x[48] <= 0)
    m.Equation(x[29] - 15*x[49] <= 0)
    m.Equation(x[30] + 5*x[50] <= 0)
    m.Equation(x[31] + 4*x[51] <= 0)
    m.Equation(x[32] + 8*x[52] <= 0)
    m.Equation(x[33] + 7*x[53] <= 0)
    m.Equation(x[34] + 6*x[54] <= 0)
    m.Equation(x[35] + 9*x[55] <= 0)
    m.Equation(x[36] + 10*x[56] <= 0)
    m.Equation(x[37] + 9*x[57] <= 0)
    m.Equation(x[38] + 6*x[58] <= 0)
    m.Equation(x[39] + 10*x[59] <= 0)
    m.Equation(x[30] + 5*x[50] >= 0)
    m.Equation(x[31] + 4*x[51] >= 0)
    m.Equation(x[32] + 8*x[52] >= 0)
    m.Equation(x[33] + 7*x[53] >= 0)
    m.Equation(x[34] + 6*x[54] >= 0)
    m.Equation(x[35] + 9*x[55] >= 0)
    m.Equation(x[36] + 10*x[56] >= 0)
    m.Equation(x[37] + 9*x[57] >= 0)
    m.Equation(x[38] + 6*x[58] >= 0)
    m.Equation(x[39] + 10*x[59] >= 0)
    m.Equation(x[40] - x[41] <= 0)
    m.Equation(x[42] - x[43] <= 0)
    m.Equation(x[44] - x[45] <= 0)
    m.Equation(x[46] - x[47] <= 0)
    m.Equation(x[48] - x[49] <= 0)
    m.Equation(x[50] + x[51] <= 1)
    m.Equation(x[50] + x[51] <= 1)
    m.Equation(x[52] + x[53] <= 1)
    m.Equation(x[52] + x[53] <= 1)
    m.Equation(x[54] + x[55] <= 1)
    m.Equation(x[54] + x[55] <= 1)
    m.Equation(x[56] + x[57] <= 1)
    m.Equation(x[56] + x[57] <= 1)
    m.Equation(x[58] + x[59] <= 1)
    m.Equation(x[58] + x[59] <= 1)
    m.Equation(x[40] - x[50] <= 0)
    m.Equation(x[41] - x[40] - x[51] <= 0)
    m.Equation(x[42] - x[52] <= 0)
    m.Equation(x[43] - x[42] - x[53] <= 0)
    m.Equation(x[44] - x[54] <= 0)
    m.Equation(x[45] - x[44] - x[55] <= 0)
    m.Equation(x[46] - x[56] <= 0)
    m.Equation(x[47] - x[46] - x[57] <= 0)
    m.Equation(x[48] - x[58] <= 0)
    m.Equation(x[49] - x[48] - x[59] <= 0)
    m.Equation(x[40] + x[42] == 1)
    m.Equation(x[41] + x[43] == 1)
    m.Equation(x[40] + x[42] - x[44] >= 0)
    m.Equation(x[41] + x[43] - x[45] >= 0)
    m.Equation(x[40] + x[42] - x[46] >= 0)
    m.Equation(x[41] + x[43] - x[47] >= 0)
    m.Equation(x[40] + x[42] - x[48] >= 0)
    m.Equation(x[41] + x[43] - x[49] >= 0)
    m.Maximize(5*x[14] - x[6] - x[7] + 10*x[15] - 2*x[22] - x[23] + 80*x[24] + 90*x[25] + 285*x[26] + 390*x[27]
        + 290*x[28] + 405*x[29] - 5*x[50] - 4*x[51] - 8*x[52] - 7*x[53] - 6*x[54] - 9*x[55] - 10*x[56]
        - 9*x[57] - 6*x[58] - 10*x[59])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
