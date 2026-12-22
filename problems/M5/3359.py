"""3359

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, maximize
Solver size:  88 variables (88 integer), 69 equations, 0 slacks
Model:        88 variables, 69 constraints (69 equalities), 182 linear or quadratic nonzeros
Features:     pure integer; equality constraints only
Reference:    25.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       3359.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, integer=integer) for _ in range(88)]
    m.Equation(x[0] == 1)
    m.Equation(x[1] - x[53] - x[54] == 0)
    m.Equation(x[2] - x[52] == 0)
    m.Equation(x[3] - x[35] - x[37] - x[42] - x[51] == 0)
    m.Equation(x[4] - x[36] == 0)
    m.Equation(x[5] - x[41] == 0)
    m.Equation(x[6] - x[38] - x[40] == 0)
    m.Equation(x[7] - x[39] == 0)
    m.Equation(x[8] - x[50] == 0)
    m.Equation(x[9] - x[43] - x[45] - x[47] - x[49] == 0)
    m.Equation(x[10] - x[44] == 0)
    m.Equation(x[11] - x[46] == 0)
    m.Equation(x[12] - x[48] == 0)
    m.Equation(x[13] - x[70] == 0)
    m.Equation(x[14] - x[56] - x[57] == 0)
    m.Equation(x[15] - x[55] == 0)
    m.Equation(x[16] - x[69] == 0)
    m.Equation(x[17] - x[59] - x[68] == 0)
    m.Equation(x[18] - x[58] == 0)
    m.Equation(x[19] - x[67] == 0)
    m.Equation(x[20] - x[61] - x[63] - x[65] - x[66] == 0)
    m.Equation(x[21] - x[60] == 0)
    m.Equation(x[22] - x[62] == 0)
    m.Equation(x[23] - x[64] == 0)
    m.Equation(x[24] - x[87] == 0)
    m.Equation(x[25] - x[71] - x[86] == 0)
    m.Equation(x[26] - x[85] == 0)
    m.Equation(x[27] - x[73] - x[74] - x[84] == 0)
    m.Equation(x[28] - x[72] == 0)
    m.Equation(x[29] - x[83] == 0)
    m.Equation(x[30] - x[82] == 0)
    m.Equation(x[31] - x[75] - x[77] - x[79] - x[81] == 0)
    m.Equation(x[32] - x[76] == 0)
    m.Equation(x[33] - x[78] == 0)
    m.Equation(x[34] - x[80] == 0)
    m.Equation(x[0] - x[52] - x[54] == 0)
    m.Equation(x[1] - x[70] == 0)
    m.Equation(x[2] - x[35] - x[36] - x[41] - x[50] == 0)
    m.Equation(x[3] - x[53] == 0)
    m.Equation(x[4] - x[37] == 0)
    m.Equation(x[5] - x[38] - x[39] == 0)
    m.Equation(x[6] - x[42] == 0)
    m.Equation(x[7] - x[40] == 0)
    m.Equation(x[8] - x[43] - x[44] - x[46] - x[48] == 0)
    m.Equation(x[9] - x[51] == 0)
    m.Equation(x[10] - x[45] == 0)
    m.Equation(x[11] - x[47] == 0)
    m.Equation(x[12] - x[49] == 0)
    m.Equation(x[13] - x[55] - x[57] == 0)
    m.Equation(x[14] - x[69] == 0)
    m.Equation(x[15] - x[56] == 0)
    m.Equation(x[16] - x[58] - x[67] == 0)
    m.Equation(x[17] - x[87] == 0)
    m.Equation(x[18] - x[59] == 0)
    m.Equation(x[19] - x[60] - x[62] - x[64] - x[66] == 0)
    m.Equation(x[20] - x[68] == 0)
    m.Equation(x[21] - x[61] == 0)
    m.Equation(x[22] - x[63] == 0)
    m.Equation(x[23] - x[65] == 0)
    m.Equation(x[24] - x[71] - x[85] == 0)
    m.Equation(x[26] - x[72] - x[74] - x[83] == 0)
    m.Equation(x[27] - x[86] == 0)
    m.Equation(x[28] - x[73] == 0)
    m.Equation(x[29] - x[82] == 0)
    m.Equation(x[30] - x[75] - x[76] - x[78] - x[80] == 0)
    m.Equation(x[31] - x[84] == 0)
    m.Equation(x[32] - x[77] == 0)
    m.Equation(x[33] - x[79] == 0)
    m.Equation(x[34] - x[81] == 0)
    m.Maximize(11*x[5] + 11*x[6] + x[21] + x[23] + x[28] + x[31] + x[33])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
