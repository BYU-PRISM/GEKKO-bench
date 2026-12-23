"""gk_setcover_m40n80

Set:          GK, Gekko models written for solver development
Application:  seeded set covering 40 rows x 80 sets
Type:         MILP, minimize
Solver size:  120 variables (80 integer), 40 equations, 40 slacks
Model:        80 variables, 40 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     pure binary; inequality constraints only
Reference:    49.0, optimal (model author (HiGHS or exact value))
Checked:      model equals the source; same answer
Source:       gk_setcover_m40n80.apm
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(80)]
    m.Equation(x[28] + x[30] + x[31] + x[40] + x[53] + x[5] + x[69] + x[73] >= 1)
    m.Equation(x[14] + x[19] + x[21] + x[26] + x[38] + x[42] + x[47] + x[54] + x[56] + x[58] + x[67] + x[69] + x[75]
        + x[76] >= 1)
    m.Equation(x[22] + x[37] + x[53] + x[61] + x[67] + x[70] + x[71] + x[7] >= 1)
    m.Equation(x[18] + x[1] + x[23] + x[34] + x[3] + x[60] + x[72] + x[77] >= 1)
    m.Equation(x[1] + x[2] + x[40] + x[43] + x[72] >= 1)
    m.Equation(x[51] + x[56] + x[66] >= 1)
    m.Equation(x[17] + x[26] + x[28] + x[2] + x[69] + x[72] + x[79] >= 1)
    m.Equation(x[17] + x[25] + x[39] + x[53] + x[5] + x[63] + x[64] + x[6] + x[78] + x[7] >= 1)
    m.Equation(x[15] + x[17] + x[18] + x[44] + x[51] + x[57] + x[62] + x[70] + x[73] >= 1)
    m.Equation(x[29] + x[40] + x[45] + x[66] + x[68] + x[71] + x[9] >= 1)
    m.Equation(x[13] + x[15] + x[18] + x[21] + x[24] + x[26] + x[27] + x[28] + x[37] + x[4] + x[50] + x[56] + x[62]
        + x[63] + x[6] + x[7] + x[8] >= 1)
    m.Equation(x[16] + x[1] + x[25] + x[46] + x[48] + x[53] + x[72] + x[76] >= 1)
    m.Equation(x[10] + x[13] + x[17] + x[44] + x[60] + x[69] + x[6] + x[76] + x[79] >= 1)
    m.Equation(x[10] + x[21] + x[22] + x[30] + x[40] + x[49] + x[50] >= 1)
    m.Equation(x[13] + x[23] + x[25] + x[28] + x[29] + x[40] + x[44] + x[48] + x[52] + x[56] + x[62] + x[63] + x[7] >= 1)
    m.Equation(x[12] + x[18] + x[1] + x[23] + x[24] + x[2] + x[47] + x[60] + x[63] + x[68] + x[73] + x[9] >= 1)
    m.Equation(x[0] + x[15] + x[1] + x[21] + x[25] + x[26] + x[33] + x[41] + x[42] + x[44] + x[60] + x[69] + x[76]
        + x[78] >= 1)
    m.Equation(x[13] + x[23] + x[26] + x[2] + x[33] + x[35] + x[50] + x[61] + x[6] + x[71] >= 1)
    m.Equation(x[18] + x[19] + x[1] + x[23] + x[26] + x[3] + x[58] + x[62] + x[64] + x[71] + x[72] + x[8] >= 1)
    m.Equation(x[0] + x[13] + x[27] + x[34] + x[39] + x[45] + x[47] + x[51] + x[65] + x[71] + x[76] + x[79] >= 1)
    m.Equation(x[10] + x[13] + x[14] + x[28] + x[30] + x[31] + x[42] + x[47] + x[48] + x[4] + x[61] + x[75] + x[76] >= 1)
    m.Equation(x[14] + x[16] + x[1] + x[24] + x[27] + x[29] + x[34] + x[35] + x[40] + x[44] + x[46] + x[55] + x[60]
        + x[68] + x[72] + x[76] + x[7] >= 1)
    m.Equation(x[31] + x[45] + x[48] + x[68] >= 1)
    m.Equation(x[0] + x[20] + x[29] + x[51] + x[55] + x[76] >= 1)
    m.Equation(x[24] + x[30] + x[60] + x[9] >= 1)
    m.Equation(x[13] + x[19] + x[25] + x[2] + x[31] + x[33] + x[65] + x[71] >= 1)
    m.Equation(x[29] + x[39] + x[4] + x[5] + x[70] >= 1)
    m.Equation(x[18] + x[22] + x[38] + x[47] + x[51] + x[57] + x[67] + x[7] >= 1)
    m.Equation(x[13] + x[20] + x[26] + x[34] + x[41] + x[43] + x[49] + x[56] + x[57] + x[58] + x[59] + x[71] + x[73] >= 1)
    m.Equation(x[10] + x[22] + x[46] + x[60] + x[63] + x[68] + x[71] >= 1)
    m.Equation(x[10] + x[17] + x[1] + x[31] + x[46] + x[51] + x[52] + x[63] + x[72] >= 1)
    m.Equation(x[12] + x[13] + x[15] + x[39] + x[43] + x[44] + x[66] + x[77] + x[78] + x[9] >= 1)
    m.Equation(x[17] + x[32] + x[36] + x[49] + x[54] + x[59] + x[61] + x[72] + x[75] + x[79] >= 1)
    m.Equation(x[17] + x[20] + x[21] + x[28] + x[29] + x[2] + x[42] + x[53] + x[56] + x[63] + x[66] + x[78] + x[7] >= 1)
    m.Equation(x[14] + x[1] + x[30] + x[32] + x[39] + x[59] + x[60] + x[66] + x[69] + x[7] >= 1)
    m.Equation(x[18] + x[31] + x[52] + x[5] + x[62] + x[69] + x[74] + x[7] >= 1)
    m.Equation(x[17] + x[27] + x[32] + x[37] + x[39] + x[46] + x[47] + x[48] + x[55] + x[76] + x[9] >= 1)
    m.Equation(x[0] + x[1] + x[24] + x[29] + x[36] + x[38] + x[46] + x[56] + x[63] >= 1)
    m.Equation(x[15] + x[21] + x[32] + x[41] + x[49] + x[61] >= 1)
    m.Equation(x[11] + x[15] + x[28] + x[34] + x[39] + x[43] + x[46] + x[55] + x[56] + x[60] + x[62] + x[63] + x[67]
        + x[69] + x[8] + x[9] >= 1)
    m.Minimize(5*x[0] + 19*x[10] + 10*x[11] + 6*x[12] + 14*x[13] + 9*x[14] + 7*x[15] + 8*x[16] + 3*x[17] + 18*x[18]
        + 17*x[19] + 10*x[1] + x[20] + 18*x[21] + 5*x[22] + 9*x[23] + 6*x[24] + 10*x[25] + 18*x[26]
        + 15*x[27] + 5*x[28] + 20*x[29] + 10*x[2] + 3*x[30] + 5*x[31] + 5*x[32] + 20*x[33] + 20*x[34]
        + 14*x[35] + 5*x[36] + x[37] + 10*x[38] + 19*x[39] + 10*x[3] + 13*x[40] + x[41] + 7*x[42]
        + 16*x[43] + 3*x[44] + 15*x[45] + 16*x[46] + 9*x[47] + 2*x[48] + 15*x[49] + 2*x[4] + 16*x[50]
        + 17*x[51] + 3*x[52] + 9*x[53] + 7*x[54] + 15*x[55] + 10*x[56] + 20*x[57] + 7*x[58] + 7*x[59]
        + 19*x[5] + 15*x[60] + 20*x[61] + 19*x[62] + 17*x[63] + 16*x[64] + 9*x[65] + 12*x[66] + 7*x[67]
        + 18*x[68] + 14*x[69] + 2*x[6] + 11*x[70] + 7*x[71] + 18*x[72] + 6*x[73] + 2*x[74] + 9*x[75]
        + x[76] + 6*x[77] + 20*x[78] + 7*x[79] + 12*x[7] + 9*x[8] + 12*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
