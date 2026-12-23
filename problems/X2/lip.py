"""lip

Set:          X2, MINLPLib
Application:  Location Item Planning
Type:         MINLP, maximize
Solver size:  129 variables (52 integer), 83 equations, 69 slacks
Model:        60 variables, 83 constraints (14 equalities), 292 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; functions: powers
Reference:    5685067.877, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       lip.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(48)]
    x += [m.Var(0, lb=0) for _ in range(8)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    m.Equation(x[56] + x[57] + x[58] + x[59] >= 1)
    m.Equation(x[0] + x[2] + x[4] + x[6] == 1)
    m.Equation(x[1] + x[3] + x[5] + x[7] == 1)
    m.Equation(x[8] + x[10] + x[12] + x[14] == 1)
    m.Equation(x[9] + x[11] + x[13] + x[15] == 1)
    m.Equation(x[16] + x[18] + x[20] + x[22] == 1)
    m.Equation(x[17] + x[19] + x[21] + x[23] == 1)
    m.Equation(x[24] + x[26] + x[28] + x[30] == 1)
    m.Equation(x[25] + x[27] + x[29] + x[31] == 1)
    m.Equation(x[32] + x[34] + x[36] + x[38] == 1)
    m.Equation(x[33] + x[35] + x[37] + x[39] == 1)
    m.Equation(x[40] + x[42] + x[44] + x[46] == 1)
    m.Equation(x[41] + x[43] + x[45] + x[47] == 1)
    m.Equation(x[0] - x[56] <= 0)
    m.Equation(x[1] - x[56] <= 0)
    m.Equation(x[2] - x[57] <= 0)
    m.Equation(x[3] - x[57] <= 0)
    m.Equation(x[4] - x[58] <= 0)
    m.Equation(x[5] - x[58] <= 0)
    m.Equation(x[6] - x[59] <= 0)
    m.Equation(x[7] - x[59] <= 0)
    m.Equation(x[8] - x[56] <= 0)
    m.Equation(x[9] - x[56] <= 0)
    m.Equation(x[10] - x[57] <= 0)
    m.Equation(x[11] - x[57] <= 0)
    m.Equation(x[12] - x[58] <= 0)
    m.Equation(x[13] - x[58] <= 0)
    m.Equation(x[14] - x[59] <= 0)
    m.Equation(x[15] - x[59] <= 0)
    m.Equation(x[16] - x[56] <= 0)
    m.Equation(x[17] - x[56] <= 0)
    m.Equation(x[18] - x[57] <= 0)
    m.Equation(x[19] - x[57] <= 0)
    m.Equation(x[20] - x[58] <= 0)
    m.Equation(x[21] - x[58] <= 0)
    m.Equation(x[22] - x[59] <= 0)
    m.Equation(x[23] - x[59] <= 0)
    m.Equation(x[24] - x[56] <= 0)
    m.Equation(x[25] - x[56] <= 0)
    m.Equation(x[26] - x[57] <= 0)
    m.Equation(x[27] - x[57] <= 0)
    m.Equation(x[28] - x[58] <= 0)
    m.Equation(x[29] - x[58] <= 0)
    m.Equation(x[30] - x[59] <= 0)
    m.Equation(x[31] - x[59] <= 0)
    m.Equation(x[32] - x[56] <= 0)
    m.Equation(x[33] - x[56] <= 0)
    m.Equation(x[34] - x[57] <= 0)
    m.Equation(x[35] - x[57] <= 0)
    m.Equation(x[36] - x[58] <= 0)
    m.Equation(x[37] - x[58] <= 0)
    m.Equation(x[38] - x[59] <= 0)
    m.Equation(x[39] - x[59] <= 0)
    m.Equation(x[40] - x[56] <= 0)
    m.Equation(x[41] - x[56] <= 0)
    m.Equation(x[42] - x[57] <= 0)
    m.Equation(x[43] - x[57] <= 0)
    m.Equation(x[44] - x[58] <= 0)
    m.Equation(x[45] - x[58] <= 0)
    m.Equation(x[46] - x[59] <= 0)
    m.Equation(x[47] - x[59] <= 0)
    m.Equation(x[0] + x[8] + x[16] + x[24] + x[32] + x[40] - x[56] >= 0)
    m.Equation(x[1] + x[9] + x[17] + x[25] + x[33] + x[41] - x[56] >= 0)
    m.Equation(x[2] + x[10] + x[18] + x[26] + x[34] + x[42] - x[57] >= 0)
    m.Equation(x[3] + x[11] + x[19] + x[27] + x[35] + x[43] - x[57] >= 0)
    m.Equation(x[4] + x[12] + x[20] + x[28] + x[36] + x[44] - x[58] >= 0)
    m.Equation(x[5] + x[13] + x[21] + x[29] + x[37] + x[45] - x[58] >= 0)
    m.Equation(x[6] + x[14] + x[22] + x[30] + x[38] + x[46] - x[59] >= 0)
    m.Equation(x[7] + x[15] + x[23] + x[31] + x[39] + x[47] - x[59] >= 0)
    m.Equation(x[48] + x[49] - 5000*x[56] <= 0)
    m.Equation(x[50] + x[51] - 3000*x[57] <= 0)
    m.Equation(x[52] + x[53] - 3000*x[58] <= 0)
    m.Equation(x[54] + x[55] - 2000*x[59] <= 0)
    m.Equation(x[48] + x[50] + x[52] + x[54] == 6000)
    m.Equation(x[49] + x[51] + x[53] + x[55] == 4800)
    m.Equation(x[48] - 1000*x[0] - 1000*x[8] - 1000*x[16] - 1000*x[24] - 1000*x[32] - 1000*x[40] >= 0)
    m.Equation(x[49] - 800*x[1] - 800*x[9] - 800*x[17] - 800*x[25] - 800*x[33] - 800*x[41] >= 0)
    m.Equation(x[50] - 1000*x[2] - 1000*x[10] - 1000*x[18] - 1000*x[26] - 1000*x[34] - 1000*x[42] >= 0)
    m.Equation(x[51] - 800*x[3] - 800*x[11] - 800*x[19] - 800*x[27] - 800*x[35] - 800*x[43] >= 0)
    m.Equation(x[52] - 1000*x[4] - 1000*x[12] - 1000*x[20] - 1000*x[28] - 1000*x[36] - 1000*x[44] >= 0)
    m.Equation(x[53] - 800*x[5] - 800*x[13] - 800*x[21] - 800*x[29] - 800*x[37] - 800*x[45] >= 0)
    m.Equation(x[54] - 1000*x[6] - 1000*x[14] - 1000*x[22] - 1000*x[30] - 1000*x[38] - 1000*x[46] >= 0)
    m.Equation(x[55] - 800*x[7] - 800*x[15] - 800*x[23] - 800*x[31] - 800*x[39] - 800*x[47] >= 0)
    t0 = m.Intermediate(55*x[48] + 455*x[49] + 50*x[50] + 450*x[51] + 55*x[52] + 455*x[53] + 55*x[54] + 455*x[55] - 80000*x[56]
        - 80000*x[57] - 80000*x[58] - 80000*x[59]
        - 39.2*((25*x[0] + 25*x[1] + 25*x[8] + 25*x[9] + 25*x[16] + 25*x[17] + 25*x[24] + 25*x[25] + 25*x[32] + 25*x[33]
        + 25*x[40] + 25*x[41])**0.5
        + (25*x[2] + 25*x[3] + 25*x[10] + 25*x[11] + 25*x[18] + 25*x[19] + 25*x[26] + 25*x[27] + 25*x[34]
        + 25*x[35] + 25*x[42] + 25*x[43])**0.5
        + (25*x[4] + 25*x[5] + 25*x[12] + 25*x[13] + 25*x[20] + 25*x[21] + 25*x[28] + 25*x[29] + 25*x[36]
        + 25*x[37] + 25*x[44] + 25*x[45])**0.5
        + (25*x[6] + 25*x[7] + 25*x[14] + 25*x[15] + 25*x[22] + 25*x[23] + 25*x[30] + 25*x[31] + 25*x[38]
        + 25*x[39] + 25*x[46] + 25*x[47])**0.5)
        + 300000*x[0] + 800000*x[1] + 300000*x[2] + 800000*x[3] + 300000*x[4] + 800000*x[5] + 300000*x[6]
        + 800000*x[7] + 300000*x[8] + 800000*x[9] + 300000*x[10] + 800000*x[11] + 300000*x[12]
        + 800000*x[13] + 300000*x[14] + 800000*x[15] + 300000*x[16] + 800000*x[17] + 300000*x[18]
        + 800000*x[19] + 300000*x[20] + 800000*x[21] + 300000*x[22] + 800000*x[23] + 300000*x[24]
        + 800000*x[25] + 300000*x[26] + 800000*x[27] + 300000*x[28] + 800000*x[29] + 300000*x[30]
        + 800000*x[31] + 300000*x[32] + 800000*x[33] + 300000*x[34] + 800000*x[35] + 300000*x[36]
        + 800000*x[37] + 300000*x[38] + 800000*x[39] + 300000*x[40] + 800000*x[41] + 300000*x[42]
        + 800000*x[43] + 300000*x[44] + 800000*x[45] + 300000*x[46] + 800000*x[47] - 100000*x[0]
        - 100000*x[8] - 100000*x[16] - 100000*x[24] - 100000*x[32] - 100000*x[40] - 400000*x[1]
        - 400000*x[9] - 400000*x[17] - 400000*x[25] - 400000*x[33] - 400000*x[41] - 100000*x[2]
        - 100000*x[10] - 100000*x[18] - 100000*x[26] - 100000*x[34] - 100000*x[42] - 400000*x[3])
    t1 = m.Intermediate(-(400000*x[11]) - 400000*x[19] - 400000*x[27] - 400000*x[35] - 400000*x[43] - 100000*x[4]
        - 100000*x[12] - 100000*x[20] - 100000*x[28] - 100000*x[36] - 100000*x[44] - 400000*x[5]
        - 400000*x[13] - 400000*x[21] - 400000*x[29] - 400000*x[37] - 400000*x[45] - 100000*x[6]
        - 100000*x[14] - 100000*x[22] - 100000*x[30] - 100000*x[38] - 100000*x[46] - 400000*x[7]
        - 400000*x[15] - 400000*x[23] - 400000*x[31] - 400000*x[39] - 400000*x[47] - 4000*x[0] - 3200*x[1]
        - 8000*x[8] - 6400*x[9] - 8000*x[16] - 6400*x[17] - 16000*x[24] - 12800*x[25] - 16000*x[32]
        - 12800*x[33] - 32000*x[40] - 25600*x[41] - 8000*x[2] - 6400*x[3] - 4000*x[10] - 3200*x[11]
        - 16000*x[18] - 12800*x[19] - 24000*x[26] - 19200*x[27] - 8000*x[34] - 6400*x[35] - 24000*x[42]
        - 19200*x[43] - 16000*x[4] - 12800*x[5] - 24000*x[12] - 19200*x[13] - 4000*x[20] - 3200*x[21]
        - 4000*x[28] - 3200*x[29] - 16000*x[36] - 12800*x[37] - 16000*x[44] - 12800*x[45] - 200000*x[6]
        - 160000*x[7] - 200000*x[14] - 160000*x[15] - 150000*x[22] - 120000*x[23] - 50000*x[30]
        - 40000*x[31] - 100000*x[38] - 80000*x[39] - 25000*x[46] - 20000*x[47])
    m.Maximize(t0 + t1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
