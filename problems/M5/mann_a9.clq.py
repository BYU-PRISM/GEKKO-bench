"""mann_a9.clq

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, maximize
Solver size:  117 variables (45 integer), 72 equations, 72 slacks
Model:        45 variables, 72 constraints (0 equalities), 189 linear or quadratic nonzeros
Features:     pure binary; inequality constraints only
Reference:    16.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       MANN_a9.clq.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(45)]
    m.Equation(x[0] + x[9] <= 1)
    m.Equation(x[1] + x[10] <= 1)
    m.Equation(x[9] + x[10] <= 1)
    m.Equation(x[2] + x[11] <= 1)
    m.Equation(x[9] + x[11] <= 1)
    m.Equation(x[10] + x[11] <= 1)
    m.Equation(x[3] + x[12] <= 1)
    m.Equation(x[4] + x[13] <= 1)
    m.Equation(x[12] + x[13] <= 1)
    m.Equation(x[5] + x[14] <= 1)
    m.Equation(x[12] + x[14] <= 1)
    m.Equation(x[13] + x[14] <= 1)
    m.Equation(x[6] + x[15] <= 1)
    m.Equation(x[7] + x[16] <= 1)
    m.Equation(x[15] + x[16] <= 1)
    m.Equation(x[8] + x[17] <= 1)
    m.Equation(x[15] + x[17] <= 1)
    m.Equation(x[16] + x[17] <= 1)
    m.Equation(x[0] + x[18] <= 1)
    m.Equation(x[4] + x[19] <= 1)
    m.Equation(x[18] + x[19] <= 1)
    m.Equation(x[8] + x[20] <= 1)
    m.Equation(x[18] + x[20] <= 1)
    m.Equation(x[19] + x[20] <= 1)
    m.Equation(x[0] + x[21] <= 1)
    m.Equation(x[3] + x[22] <= 1)
    m.Equation(x[21] + x[22] <= 1)
    m.Equation(x[7] + x[23] <= 1)
    m.Equation(x[21] + x[23] <= 1)
    m.Equation(x[22] + x[23] <= 1)
    m.Equation(x[0] + x[24] <= 1)
    m.Equation(x[5] + x[25] <= 1)
    m.Equation(x[24] + x[25] <= 1)
    m.Equation(x[6] + x[26] <= 1)
    m.Equation(x[24] + x[26] <= 1)
    m.Equation(x[25] + x[26] <= 1)
    m.Equation(x[1] + x[27] <= 1)
    m.Equation(x[3] + x[28] <= 1)
    m.Equation(x[27] + x[28] <= 1)
    m.Equation(x[8] + x[29] <= 1)
    m.Equation(x[27] + x[29] <= 1)
    m.Equation(x[28] + x[29] <= 1)
    m.Equation(x[1] + x[30] <= 1)
    m.Equation(x[4] + x[31] <= 1)
    m.Equation(x[30] + x[31] <= 1)
    m.Equation(x[6] + x[32] <= 1)
    m.Equation(x[30] + x[32] <= 1)
    m.Equation(x[31] + x[32] <= 1)
    m.Equation(x[1] + x[33] <= 1)
    m.Equation(x[5] + x[34] <= 1)
    m.Equation(x[33] + x[34] <= 1)
    m.Equation(x[7] + x[35] <= 1)
    m.Equation(x[33] + x[35] <= 1)
    m.Equation(x[34] + x[35] <= 1)
    m.Equation(x[2] + x[36] <= 1)
    m.Equation(x[5] + x[37] <= 1)
    m.Equation(x[36] + x[37] <= 1)
    m.Equation(x[8] + x[38] <= 1)
    m.Equation(x[36] + x[38] <= 1)
    m.Equation(x[37] + x[38] <= 1)
    m.Equation(x[2] + x[39] <= 1)
    m.Equation(x[4] + x[40] <= 1)
    m.Equation(x[39] + x[40] <= 1)
    m.Equation(x[7] + x[41] <= 1)
    m.Equation(x[39] + x[41] <= 1)
    m.Equation(x[40] + x[41] <= 1)
    m.Equation(x[2] + x[42] <= 1)
    m.Equation(x[3] + x[43] <= 1)
    m.Equation(x[42] + x[43] <= 1)
    m.Equation(x[6] + x[44] <= 1)
    m.Equation(x[42] + x[44] <= 1)
    m.Equation(x[43] + x[44] <= 1)
    m.Maximize(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13]
        + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25]
        + x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32] + x[33] + x[34] + x[35] + x[36] + x[37]
        + x[38] + x[39] + x[40] + x[41] + x[42] + x[43] + x[44])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
