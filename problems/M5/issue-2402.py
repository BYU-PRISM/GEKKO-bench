"""issue-2402

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  44 variables (36 integer), 32 equations, 8 slacks
Model:        36 variables, 32 constraints (24 equalities), 344 linear or quadratic nonzeros
Features:     infeasible; pure binary; no objective (feasibility)
Reference:    infeasible (HiGHS on the source file)
Checked:      model equals the source; infeasible, as the source
Source:       issue-2402.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(36)]
    m.Equation(x[0] + x[12] + x[24] == 1)
    m.Equation(x[1] + x[13] + x[25] == 1)
    m.Equation(x[2] + x[14] + x[26] == 1)
    m.Equation(x[3] + x[15] + x[27] == 1)
    m.Equation(x[4] + x[16] + x[28] == 1)
    m.Equation(x[5] + x[17] + x[29] == 1)
    m.Equation(x[6] + x[18] + x[30] == 1)
    m.Equation(x[7] + x[19] + x[31] == 1)
    m.Equation(x[8] + x[20] + x[32] == 1)
    m.Equation(x[9] + x[21] + x[33] == 1)
    m.Equation(x[10] + x[22] + x[34] == 1)
    m.Equation(x[11] + x[23] + x[35] == 1)
    m.Equation(x[1] - x[0] + x[24] - x[25] >= 0)
    m.Equation(x[2] - x[1] + x[25] - x[26] >= 0)
    m.Equation(x[4] - x[3] + x[27] - x[28] >= 0)
    m.Equation(x[5] - x[4] + x[28] - x[29] >= 0)
    m.Equation(x[7] - x[6] + x[30] - x[31] >= 0)
    m.Equation(x[8] - x[7] + x[31] - x[32] >= 0)
    m.Equation(x[10] - x[9] + x[33] - x[34] >= 0)
    m.Equation(x[11] - x[10] + x[34] - x[35] >= 0)
    m.Equation(x[12] + x[13] + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] == 0)
    m.Equation(x[24] - x[0] - x[1] - x[2] - x[3] - x[4] - x[5] - x[6] - x[7] - x[8] - x[9] - x[10] - x[11] + x[25]
        + x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32] + x[33] + x[34] + x[35] == 0)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[24] + x[25]
        + x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32] + x[33] + x[34] + x[35] == 12)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[24] + x[25]
        + x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32] + x[33] + x[34] + x[35] == 12)
    m.Equation(x[6] - x[0] - x[1] - x[2] - x[3] - x[4] - x[5] + x[7] + x[8] + x[9] + x[10] + x[11] + x[24] + x[25]
        + x[26] + x[27] + x[28] + x[29] - x[30] - x[31] - x[32] - x[33] - x[34] - x[35] == 0)
    m.Equation(x[3] - x[0] - x[1] - x[2] + x[4] + x[5] - x[6] - x[7] - x[8] + x[9] + x[10] + x[11] + x[24] + x[25]
        + x[26] - x[27] - x[28] - x[29] + x[30] + x[31] + x[32] - x[33] - x[34] - x[35] == 0)
    m.Equation(x[24] - x[0] - x[1] - x[2] - x[3] - x[4] - x[5] - x[6] - x[7] - x[8] - x[9] - x[10] - x[11] + x[25]
        + x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32] + x[33] + x[34] + x[35] == 0)
    m.Equation(x[3] - x[0] - x[1] - x[2] + x[4] + x[5] + x[6] + x[7] + x[8] - x[9] - x[10] - x[11] + x[24] + x[25]
        + x[26] - x[27] - x[28] - x[29] - x[30] - x[31] - x[32] + x[33] + x[34] + x[35] == 0)
    m.Equation(x[3] - x[0] - x[1] - x[2] + x[4] + x[5] + x[6] + x[7] + x[8] - x[9] - x[10] - x[11] + x[24] + x[25]
        + x[26] - x[27] - x[28] - x[29] - x[30] - x[31] - x[32] + x[33] + x[34] + x[35] == 0)
    m.Equation(x[24] - x[0] - x[1] - x[2] - x[3] - x[4] - x[5] - x[6] - x[7] - x[8] - x[9] - x[10] - x[11] + x[25]
        + x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32] + x[33] + x[34] + x[35] == 0)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] - x[6] - x[7] - x[8] - x[9] - x[10] - x[11] + x[24] + x[25]
        + x[26] + x[27] + x[28] + x[29] - x[30] - x[31] - x[32] - x[33] - x[34] - x[35] == 0)
    m.Equation(x[0] + x[1] + x[2] - x[3] - x[4] - x[5] + x[6] + x[7] + x[8] - x[9] - x[10] - x[11] + x[24] + x[25]
        + x[26] - x[27] - x[28] - x[29] + x[30] + x[31] + x[32] - x[33] - x[34] - x[35] == 0)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
