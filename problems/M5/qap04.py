"""qap04

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         LP, minimize
Solver size:  88 variables (0 integer), 104 equations, 0 slacks
Model:        88 variables, 104 constraints (104 equalities), 464 linear or quadratic nonzeros
Features:     equality constraints only
Reference:    32.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       qap04.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(88)]
    m.Equation(x[0] + x[1] + x[2] + x[3] == 1)
    m.Equation(x[4] + x[5] + x[6] + x[7] == 1)
    m.Equation(x[8] + x[9] + x[10] + x[11] == 1)
    m.Equation(x[12] + x[13] + x[14] + x[15] == 1)
    m.Equation(x[0] + x[4] + x[8] + x[12] == 1)
    m.Equation(x[1] + x[5] + x[9] + x[13] == 1)
    m.Equation(x[2] + x[6] + x[10] + x[14] == 1)
    m.Equation(x[3] + x[7] + x[11] + x[15] == 1)
    m.Equation(x[16] - x[0] + x[17] + x[18] == 0)
    m.Equation(x[19] - x[0] + x[20] + x[21] == 0)
    m.Equation(x[22] - x[0] + x[23] + x[24] == 0)
    m.Equation(x[16] - x[0] + x[19] + x[22] == 0)
    m.Equation(x[17] - x[0] + x[20] + x[23] == 0)
    m.Equation(x[18] - x[0] + x[21] + x[24] == 0)
    m.Equation(x[25] - x[1] + x[26] + x[27] == 0)
    m.Equation(x[28] - x[1] + x[29] + x[30] == 0)
    m.Equation(x[31] - x[1] + x[32] + x[33] == 0)
    m.Equation(x[25] - x[1] + x[28] + x[31] == 0)
    m.Equation(x[26] - x[1] + x[29] + x[32] == 0)
    m.Equation(x[27] - x[1] + x[30] + x[33] == 0)
    m.Equation(x[34] - x[2] + x[35] + x[36] == 0)
    m.Equation(x[37] - x[2] + x[38] + x[39] == 0)
    m.Equation(x[40] - x[2] + x[41] + x[42] == 0)
    m.Equation(x[34] - x[2] + x[37] + x[40] == 0)
    m.Equation(x[35] - x[2] + x[38] + x[41] == 0)
    m.Equation(x[36] - x[2] + x[39] + x[42] == 0)
    m.Equation(x[43] - x[3] + x[44] + x[45] == 0)
    m.Equation(x[46] - x[3] + x[47] + x[48] == 0)
    m.Equation(x[49] - x[3] + x[50] + x[51] == 0)
    m.Equation(x[43] - x[3] + x[46] + x[49] == 0)
    m.Equation(x[44] - x[3] + x[47] + x[50] == 0)
    m.Equation(x[45] - x[3] + x[48] + x[51] == 0)
    m.Equation(x[25] - x[4] + x[34] + x[43] == 0)
    m.Equation(x[52] - x[4] + x[53] + x[54] == 0)
    m.Equation(x[55] - x[4] + x[56] + x[57] == 0)
    m.Equation(x[25] - x[4] + x[52] + x[55] == 0)
    m.Equation(x[34] - x[4] + x[53] + x[56] == 0)
    m.Equation(x[43] - x[4] + x[54] + x[57] == 0)
    m.Equation(x[16] - x[5] + x[35] + x[44] == 0)
    m.Equation(x[58] - x[5] + x[59] + x[60] == 0)
    m.Equation(x[61] - x[5] + x[62] + x[63] == 0)
    m.Equation(x[16] - x[5] + x[58] + x[61] == 0)
    m.Equation(x[35] - x[5] + x[59] + x[62] == 0)
    m.Equation(x[44] - x[5] + x[60] + x[63] == 0)
    m.Equation(x[17] - x[6] + x[26] + x[45] == 0)
    m.Equation(x[64] - x[6] + x[65] + x[66] == 0)
    m.Equation(x[67] - x[6] + x[68] + x[69] == 0)
    m.Equation(x[17] - x[6] + x[64] + x[67] == 0)
    m.Equation(x[26] - x[6] + x[65] + x[68] == 0)
    m.Equation(x[45] - x[6] + x[66] + x[69] == 0)
    m.Equation(x[18] - x[7] + x[27] + x[36] == 0)
    m.Equation(x[70] - x[7] + x[71] + x[72] == 0)
    m.Equation(x[73] - x[7] + x[74] + x[75] == 0)
    m.Equation(x[18] - x[7] + x[70] + x[73] == 0)
    m.Equation(x[27] - x[7] + x[71] + x[74] == 0)
    m.Equation(x[36] - x[7] + x[72] + x[75] == 0)
    m.Equation(x[28] - x[8] + x[37] + x[46] == 0)
    m.Equation(x[58] - x[8] + x[64] + x[70] == 0)
    m.Equation(x[76] - x[8] + x[77] + x[78] == 0)
    m.Equation(x[28] - x[8] + x[58] + x[76] == 0)
    m.Equation(x[37] - x[8] + x[64] + x[77] == 0)
    m.Equation(x[46] - x[8] + x[70] + x[78] == 0)
    m.Equation(x[19] - x[9] + x[38] + x[47] == 0)
    m.Equation(x[52] - x[9] + x[65] + x[71] == 0)
    m.Equation(x[79] - x[9] + x[80] + x[81] == 0)
    m.Equation(x[19] - x[9] + x[52] + x[79] == 0)
    m.Equation(x[38] - x[9] + x[65] + x[80] == 0)
    m.Equation(x[47] - x[9] + x[71] + x[81] == 0)
    m.Equation(x[20] - x[10] + x[29] + x[48] == 0)
    m.Equation(x[53] - x[10] + x[59] + x[72] == 0)
    m.Equation(x[82] - x[10] + x[83] + x[84] == 0)
    m.Equation(x[20] - x[10] + x[53] + x[82] == 0)
    m.Equation(x[29] - x[10] + x[59] + x[83] == 0)
    m.Equation(x[48] - x[10] + x[72] + x[84] == 0)
    m.Equation(x[21] - x[11] + x[30] + x[39] == 0)
    m.Equation(x[54] - x[11] + x[60] + x[66] == 0)
    m.Equation(x[85] - x[11] + x[86] + x[87] == 0)
    m.Equation(x[21] - x[11] + x[54] + x[85] == 0)
    m.Equation(x[30] - x[11] + x[60] + x[86] == 0)
    m.Equation(x[39] - x[11] + x[66] + x[87] == 0)
    m.Equation(x[31] - x[12] + x[40] + x[49] == 0)
    m.Equation(x[61] - x[12] + x[67] + x[73] == 0)
    m.Equation(x[79] - x[12] + x[82] + x[85] == 0)
    m.Equation(x[31] - x[12] + x[61] + x[79] == 0)
    m.Equation(x[40] - x[12] + x[67] + x[82] == 0)
    m.Equation(x[49] - x[12] + x[73] + x[85] == 0)
    m.Equation(x[22] - x[13] + x[41] + x[50] == 0)
    m.Equation(x[55] - x[13] + x[68] + x[74] == 0)
    m.Equation(x[76] - x[13] + x[83] + x[86] == 0)
    m.Equation(x[22] - x[13] + x[55] + x[76] == 0)
    m.Equation(x[41] - x[13] + x[68] + x[83] == 0)
    m.Equation(x[50] - x[13] + x[74] + x[86] == 0)
    m.Equation(x[23] - x[14] + x[32] + x[51] == 0)
    m.Equation(x[56] - x[14] + x[62] + x[75] == 0)
    m.Equation(x[77] - x[14] + x[80] + x[87] == 0)
    m.Equation(x[23] - x[14] + x[56] + x[77] == 0)
    m.Equation(x[32] - x[14] + x[62] + x[80] == 0)
    m.Equation(x[51] - x[14] + x[75] + x[87] == 0)
    m.Equation(x[24] - x[15] + x[33] + x[42] == 0)
    m.Equation(x[57] - x[15] + x[63] + x[69] == 0)
    m.Equation(x[78] - x[15] + x[81] + x[84] == 0)
    m.Equation(x[24] - x[15] + x[57] + x[78] == 0)
    m.Equation(x[33] - x[15] + x[63] + x[81] == 0)
    m.Equation(x[42] - x[15] + x[69] + x[84] == 0)
    m.Minimize(10*x[16] + 20*x[17] + 30*x[18] + 4*x[19] + 8*x[20] + 12*x[21] + 8*x[22] + 16*x[23] + 24*x[24]
        + 10*x[25] + 10*x[26] + 20*x[27] + 4*x[28] + 4*x[29] + 8*x[30] + 8*x[31] + 8*x[32] + 16*x[33]
        + 20*x[34] + 10*x[35] + 10*x[36] + 8*x[37] + 4*x[38] + 4*x[39] + 16*x[40] + 8*x[41] + 8*x[42]
        + 30*x[43] + 20*x[44] + 10*x[45] + 12*x[46] + 8*x[47] + 4*x[48] + 24*x[49] + 16*x[50] + 8*x[51]
        + 6*x[52] + 12*x[53] + 18*x[54] + 6*x[58] + 6*x[59] + 12*x[60] + 12*x[64] + 6*x[65] + 6*x[66]
        + 18*x[70] + 12*x[71] + 6*x[72])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
