"""b-ball

Set:          M3, MIPLIB 2017 collection, easy part
Application:  application not documented by the source
Type:         MILP, minimize
Solver size:  111 variables (88 integer), 30 equations, 11 slacks
Model:        100 variables, 30 constraints (19 equalities), 210 linear or quadratic nonzeros
Features:     mixed binary
Reference:    -1.5, optimal (MIPLIB 2017 .solu file)
Checked:      model equals the source; not solved in the time limit
Source:       b-ball.mps.gz
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(12)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(88)]
    m.Equation(x[0] - x[1] <= 0)
    m.Equation(x[0] - x[2] <= 0)
    m.Equation(x[0] - x[3] <= 0)
    m.Equation(x[0] - x[4] <= 0)
    m.Equation(x[0] - x[5] <= 0)
    m.Equation(x[0] - x[6] <= 0)
    m.Equation(x[0] - x[7] <= 0)
    m.Equation(x[0] - x[8] <= 0)
    m.Equation(x[0] - x[9] <= 0)
    m.Equation(x[0] - x[10] <= 0)
    m.Equation(x[0] - x[11] <= 0)
    m.Equation(2*x[1] - x[12] - x[13] - x[14] - x[15] - x[16] - x[17] - x[18] - x[19] == 0)
    m.Equation(2*x[2] - x[20] - x[21] - x[22] - x[23] - x[24] - x[25] - x[26] - x[27] == 0)
    m.Equation(2*x[3] - x[28] - x[29] - x[30] - x[31] - x[32] - x[33] - x[34] - x[35] == 0)
    m.Equation(2*x[4] - x[36] - x[37] - x[38] - x[39] - x[40] - x[41] - x[42] - x[43] == 0)
    m.Equation(2*x[5] - x[44] - x[45] - x[46] - x[47] - x[48] - x[49] - x[50] - x[51] == 0)
    m.Equation(2*x[6] - x[52] - x[53] - x[54] - x[55] - x[56] - x[57] - x[58] - x[59] == 0)
    m.Equation(2*x[7] - x[60] - x[61] - x[62] - x[63] - x[64] - x[65] - x[66] - x[67] == 0)
    m.Equation(2*x[8] - x[68] - x[69] - x[70] - x[71] - x[72] - x[73] - x[74] - x[75] == 0)
    m.Equation(2*x[9] - x[76] - x[77] - x[78] - x[79] - x[80] - x[81] - x[82] - x[83] == 0)
    m.Equation(2*x[10] - x[84] - x[85] - x[86] - x[87] - x[88] - x[89] - x[90] - x[91] == 0)
    m.Equation(2*x[11] - x[92] - x[93] - x[94] - x[95] - x[96] - x[97] - x[98] - x[99] == 0)
    m.Equation(x[12] + x[20] + x[28] + x[36] + x[44] + x[52] + x[60] + x[68] + x[76] + x[84] + x[92] == 5)
    m.Equation(x[13] + x[21] + x[29] + x[37] + x[45] + x[53] + x[61] + x[69] + x[77] + x[85] + x[93] == 5)
    m.Equation(x[14] + x[22] + x[30] + x[38] + x[46] + x[54] + x[62] + x[70] + x[78] + x[86] + x[94] == 5)
    m.Equation(x[15] + x[23] + x[31] + x[39] + x[47] + x[55] + x[63] + x[71] + x[79] + x[87] + x[95] == 5)
    m.Equation(x[16] + x[24] + x[32] + x[40] + x[48] + x[56] + x[64] + x[72] + x[80] + x[88] + x[96] == 5)
    m.Equation(x[17] + x[25] + x[33] + x[41] + x[49] + x[57] + x[65] + x[73] + x[81] + x[89] + x[97] == 5)
    m.Equation(x[18] + x[26] + x[34] + x[42] + x[50] + x[58] + x[66] + x[74] + x[82] + x[90] + x[98] == 5)
    m.Equation(x[19] + x[27] + x[35] + x[43] + x[51] + x[59] + x[67] + x[75] + x[83] + x[91] + x[99] == 5)
    m.Minimize(-x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
