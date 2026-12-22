"""ex1243

Set:          X2, MINLPLib
Application:  Simultaneous Optimization for HEN Synthesis
Type:         MINLP, minimize
Solver size:  140 variables (16 integer), 96 equations, 72 slacks
Model:        68 variables, 96 constraints (24 equalities), 292 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; functions: division
Reference:    83402.50641, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex1243.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(16)]
    x += [m.Var(1, lb=1) for _ in range(20)]
    x += [m.Var(333, lb=333, ub=443) for _ in range(4)]
    x += [m.Var(303, lb=303, ub=423) for _ in range(4)]
    x += [m.Var(293, lb=293, ub=408) for _ in range(4)]
    x += [m.Var(353, lb=353, ub=413) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(16)]
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[12] == 3300)
    m.Equation(x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[13] == 1800)
    m.Equation(x[0] + x[1] + x[2] + x[6] + x[7] + x[8] + x[14] == 2300)
    m.Equation(x[3] + x[4] + x[5] + x[9] + x[10] + x[11] + x[15] == 2400)
    m.Equation(30*x[36] - x[0] - x[3] - 30*x[37] == 0)
    m.Equation(30*x[37] - x[1] - x[4] - 30*x[38] == 0)
    m.Equation(30*x[38] - x[2] - x[5] - 30*x[39] == 0)
    m.Equation(15*x[40] - x[6] - x[9] - 15*x[41] == 0)
    m.Equation(15*x[41] - x[7] - x[10] - 15*x[42] == 0)
    m.Equation(15*x[42] - x[8] - x[11] - 15*x[43] == 0)
    m.Equation(20*x[44] - x[0] - x[6] - 20*x[45] == 0)
    m.Equation(20*x[45] - x[1] - x[7] - 20*x[46] == 0)
    m.Equation(20*x[46] - x[2] - x[8] - 20*x[47] == 0)
    m.Equation(40*x[48] - x[3] - x[9] - 40*x[49] == 0)
    m.Equation(40*x[49] - x[4] - x[10] - 40*x[50] == 0)
    m.Equation(40*x[50] - x[5] - x[11] - 40*x[51] == 0)
    m.Equation(x[36] == 443)
    m.Equation(x[40] == 423)
    m.Equation(x[46] == 293)
    m.Equation(x[50] == 353)
    m.Equation(x[37] - x[36] <= 0)
    m.Equation(x[38] - x[37] <= 0)
    m.Equation(x[39] - x[38] <= 0)
    m.Equation(x[41] - x[40] <= 0)
    m.Equation(x[42] - x[41] <= 0)
    m.Equation(x[43] - x[42] <= 0)
    m.Equation(x[45] - x[44] <= 0)
    m.Equation(x[46] - x[45] <= 0)
    m.Equation(x[47] - x[46] <= 0)
    m.Equation(x[49] - x[48] <= 0)
    m.Equation(x[50] - x[49] <= 0)
    m.Equation(x[51] - x[50] <= 0)
    m.Equation(-x[38] <= -333)
    m.Equation(-x[42] <= -303)
    m.Equation(x[44] <= 408)
    m.Equation(x[48] <= 413)
    m.Equation(30*x[38] - x[12] == 9990)
    m.Equation(15*x[42] - x[13] == 4545)
    m.Equation(x[14] + 20*x[44] == 8160)
    m.Equation(x[15] + 40*x[48] == 16520)
    m.Equation(x[0] - 2300*x[52] <= 0)
    m.Equation(x[1] - 2300*x[53] <= 0)
    m.Equation(x[2] - 2300*x[54] <= 0)
    m.Equation(x[3] - 2400*x[55] <= 0)
    m.Equation(x[4] - 2400*x[56] <= 0)
    m.Equation(x[5] - 2400*x[57] <= 0)
    m.Equation(x[6] - 1800*x[58] <= 0)
    m.Equation(x[7] - 1800*x[59] <= 0)
    m.Equation(x[8] - 1800*x[60] <= 0)
    m.Equation(x[9] - 1800*x[61] <= 0)
    m.Equation(x[10] - 1800*x[62] <= 0)
    m.Equation(x[11] - 1800*x[63] <= 0)
    m.Equation(x[12] - 3300*x[64] <= 0)
    m.Equation(x[13] - 1800*x[65] <= 0)
    m.Equation(x[14] - 2300*x[66] <= 0)
    m.Equation(x[15] - 2400*x[67] <= 0)
    m.Equation(x[16] - x[36] + x[44] + 150*x[52] <= 150)
    m.Equation(x[17] - x[37] + x[45] + 150*x[53] <= 150)
    m.Equation(x[18] - x[38] + x[46] + 150*x[54] <= 150)
    m.Equation(x[20] - x[36] + x[48] + 90*x[55] <= 90)
    m.Equation(x[21] - x[37] + x[49] + 90*x[56] <= 90)
    m.Equation(x[22] - x[38] + x[50] + 90*x[57] <= 90)
    m.Equation(x[24] - x[40] + x[44] + 130*x[58] <= 130)
    m.Equation(x[25] - x[41] + x[45] + 130*x[59] <= 130)
    m.Equation(x[26] - x[42] + x[46] + 130*x[60] <= 130)
    m.Equation(x[28] - x[40] + x[48] + 70*x[61] <= 70)
    m.Equation(x[29] - x[41] + x[49] + 70*x[62] <= 70)
    m.Equation(x[30] - x[42] + x[50] + 70*x[63] <= 70)
    m.Equation(x[17] - x[37] + x[45] + 150*x[52] <= 150)
    m.Equation(x[18] - x[38] + x[46] + 150*x[53] <= 150)
    m.Equation(x[19] - x[39] + x[47] + 150*x[54] <= 150)
    m.Equation(x[21] - x[37] + x[49] + 90*x[55] <= 90)
    m.Equation(x[22] - x[38] + x[50] + 90*x[56] <= 90)
    m.Equation(x[23] - x[39] + x[51] + 90*x[57] <= 90)
    m.Equation(x[25] - x[41] + x[45] + 130*x[58] <= 130)
    m.Equation(x[26] - x[42] + x[46] + 130*x[59] <= 130)
    m.Equation(x[27] - x[43] + x[47] + 130*x[60] <= 130)
    m.Equation(x[29] - x[41] + x[49] + 70*x[61] <= 70)
    m.Equation(x[30] - x[42] + x[50] + 70*x[62] <= 70)
    m.Equation(x[31] - x[43] + x[51] + 70*x[63] <= 70)
    m.Equation(x[32] - x[38] <= -313)
    m.Equation(x[33] - x[42] <= -313)
    m.Equation(x[34] + x[44] <= 450)
    m.Equation(x[35] + x[48] <= 450)
    m.Equation(x[52] + x[58] <= 1)
    m.Equation(x[53] + x[59] <= 1)
    m.Equation(x[54] + x[60] <= 1)
    m.Equation(x[55] + x[61] <= 1)
    m.Equation(x[56] + x[62] <= 1)
    m.Equation(x[57] + x[63] <= 1)
    m.Equation(x[52] + x[55] <= 1)
    m.Equation(x[53] + x[56] <= 1)
    m.Equation(x[54] + x[57] <= 1)
    m.Equation(x[58] + x[61] <= 1)
    m.Equation(x[59] + x[62] <= 1)
    m.Equation(x[60] + x[63] <= 1)
    m.Minimize(6250*x[52] + 6250*x[53] + 6250*x[54] + 6250*x[55] + 6250*x[56] + 6250*x[57] + 6250*x[58] + 6250*x[59]
        + 6250*x[60] + 6250*x[61] + 6250*x[62] + 6250*x[63] + 6250*x[64] + 6250*x[65] + 6250*x[66]
        + 6250*x[67] + 208.15*x[0]/(x[16] + x[17]) + 208.15*x[1]/(x[17] + x[18])
        + 208.15*x[2]/(x[18] + x[19]) + 208.15*x[3]/(x[20] + x[21]) + 208.15*x[4]/(x[21] + x[22])
        + 208.15*x[5]/(x[22] + x[23]) + 208.15*x[6]/(x[24] + x[25]) + 208.15*x[7]/(x[25] + x[26])
        + 208.15*x[8]/(x[26] + x[27]) + 208.15*x[9]/(x[28] + x[29]) + 208.15*x[10]/(x[29] + x[30])
        + 208.15*x[11]/(x[30] + x[31]) + 208.15*x[12]/(x[32] + 40) + 208.15*x[13]/(x[33] + 10)
        + 166.516666666667*x[14]/(x[34] + 42) + 166.516666666667*x[15]/(x[35] + 37) + 80*x[14] + 80*x[15]
        + 20*x[12] + 20*x[13])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
