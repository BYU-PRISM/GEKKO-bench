"""3611

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  93 variables (12 integer), 65 equations, 19 slacks
Model:        74 variables, 65 constraints (46 equalities), 223 linear or quadratic nonzeros
Features:     mixed binary
Reference:    -1600.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       3611.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    x += [m.Var(0, lb=0) for _ in range(62)]
    m.Equation(x[51] - x[48] - x[49] + x[52] == 0)
    m.Equation(x[44] - x[45] == 0)
    m.Equation(x[39] - x[40] == 0)
    m.Equation(x[0] - x[1] + x[53] == 0)
    m.Equation(x[55] - x[54] == 0)
    m.Equation(x[55] - x[54] == 0)
    m.Equation(x[49] - x[50] - x[52] + x[56] == 0)
    m.Equation(x[57] - x[55] == 0)
    m.Equation(x[57] - x[55] == 0)
    m.Equation(400*x[2] - x[14] + x[58] <= 400)
    m.Equation(x[59] - x[57] == 5)
    m.Equation(x[0] - x[1] + x[60] == 0)
    m.Equation(x[4] - x[5] + x[61] == 0)
    m.Equation(400*x[1] + x[13] - x[62] <= 400)
    m.Equation(x[59] - x[57] == 5)
    m.Equation(x[9] - x[8] + x[38] + x[63] - x[64] == 0)
    m.Equation(x[26] - 400*x[9] <= 0)
    m.Equation(x[11] - x[10] + x[27] == 0)
    m.Equation(x[10] - x[11] + x[38] - x[39] == 0)
    m.Equation(400*x[10] - x[28] + x[57] <= 400)
    m.Equation(x[16] <= 400)
    m.Equation(x[7] - x[6] + x[21] == 0)
    m.Equation(400*x[5] + x[19] - x[65] <= 400)
    m.Equation(x[54] - x[66] == 0)
    m.Equation(x[0] - x[1] + x[67] == 0)
    m.Equation(x[43] - x[44] == 0)
    m.Equation(x[7] - x[6] + x[30] == 0)
    m.Equation(x[20] - x[68] == 0)
    m.Equation(x[69] - x[66] == 5)
    m.Equation(400*x[8] - x[25] + x[55] <= 400)
    m.Equation(x[41] - x[42] == 0)
    m.Equation(400*x[11] + x[29] - x[57] <= 400)
    m.Equation(x[7] - x[6] + x[37] == 0)
    m.Equation(x[9] - x[8] + x[31] == 0)
    m.Equation(x[58] - x[62] == 0)
    m.Equation(400*x[4] - x[18] + x[65] <= 400)
    m.Equation(400*x[9] + x[26] - x[55] <= 400)
    m.Equation(x[46] - x[47] == 0)
    m.Equation(x[9] - x[8] + x[24] == 0)
    m.Equation(x[70] - x[58] == 0)
    m.Equation(x[47] - x[35] + x[48] - x[51] == 0)
    m.Equation(x[65] - x[70] == 0)
    m.Equation(x[19] - 400*x[5] <= 0)
    m.Equation(400*x[0] - x[12] + x[62] <= 400)
    m.Equation(x[42] - x[43] == 0)
    m.Equation(x[68] - x[65] == 0)
    m.Equation(x[0] - x[1] + x[71] == 0)
    m.Equation(x[69] - x[68] == 0)
    m.Equation(x[16] - x[70] == 0)
    m.Equation(x[2] - x[3] == 0)
    m.Equation(x[6] - x[7] + x[63] - x[64] == 0)
    m.Equation(400*x[6] - x[22] + x[54] <= 400)
    m.Equation(x[7] - x[6] + x[36] == 0)
    m.Equation(x[0] - x[1] + x[72] == 0)
    m.Equation(400*x[7] + x[23] - x[54] <= 400)
    m.Equation(x[33] - x[34] + x[45] - x[46] == 0)
    m.Equation(x[23] - 400*x[7] <= 0)
    m.Equation(x[15] - 400*x[3] <= 0)
    m.Equation(x[4] - x[5] + x[17] == 0)
    m.Equation(400*x[3] + x[15] - x[58] <= 400)
    m.Equation(x[13] - 400*x[1] <= 0)
    m.Equation(x[29] - 400*x[11] <= 0)
    m.Equation(x[4] - x[5] + x[73] == 0)
    m.Equation(x[40] - x[41] == 0)
    m.Equation(x[11] - x[10] + x[32] == 0)
    m.Minimize(2738*x[1] - 2738*x[0] - 2778*x[2] + 2778*x[3] - 2756*x[4] + 2756*x[5] - 2702*x[6] + 2702*x[7]
        - 2678*x[8] + 2678*x[9] - 2660*x[10] + 2660*x[11] + 2*x[12] - 2*x[13] + 2*x[14] - 2*x[15]
        - 2*x[16] - 300*x[17] + 2*x[18] - 2*x[19] - 2*x[20] + 910*x[21] + 2*x[22] - 2*x[23] + 910*x[24]
        + 2*x[25] - 2*x[26] + 910*x[27] + 2*x[28] - 2*x[29] + 910*x[30] + 910*x[31] + 910*x[32] - 39*x[33]
        + 39*x[34] + 13*x[35] + 260*x[36] + 324*x[37] + 13*x[38] + 13*x[39] + 13*x[40] + 13*x[41]
        + 13*x[42] + 13*x[43] + 13*x[44] + 13*x[45] + 13*x[46] + 13*x[47] + 13*x[48] + 14*x[49] + 14*x[50])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
