"""stein27_inf

Set:          M5, HiGHS and SCIP regression instances
Application:  Steiner triple covering
Type:         MILP, minimize
Solver size:  146 variables (27 integer), 119 equations, 119 slacks
Model:        27 variables, 119 constraints (0 equalities), 432 linear or quadratic nonzeros
Features:     infeasible; pure binary; inequality constraints only
Reference:    infeasible (HiGHS on the source file)
Checked:      model equals the source; infeasible, as the source
Source:       stein27_inf.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(27)]
    m.Equation(x[2] + x[3] + x[4] >= 1)
    m.Equation(x[1] + x[3] + x[5] >= 1)
    m.Equation(x[1] + x[2] + x[6] >= 1)
    m.Equation(x[5] + x[6] + x[7] >= 1)
    m.Equation(x[4] + x[6] + x[8] >= 1)
    m.Equation(x[4] + x[5] + x[9] >= 1)
    m.Equation(x[1] + x[8] + x[9] >= 1)
    m.Equation(x[2] + x[7] + x[9] >= 1)
    m.Equation(x[3] + x[7] + x[8] >= 1)
    m.Equation(x[1] + x[4] + x[7] >= 1)
    m.Equation(x[2] + x[5] + x[8] >= 1)
    m.Equation(x[3] + x[6] + x[9] >= 1)
    m.Equation(x[11] + x[12] + x[13] >= 1)
    m.Equation(x[10] + x[12] + x[14] >= 1)
    m.Equation(x[10] + x[11] + x[15] >= 1)
    m.Equation(x[14] + x[15] + x[16] >= 1)
    m.Equation(x[13] + x[15] + x[17] >= 1)
    m.Equation(x[13] + x[14] + x[18] >= 1)
    m.Equation(x[10] + x[17] + x[18] >= 1)
    m.Equation(x[11] + x[16] + x[18] >= 1)
    m.Equation(x[12] + x[16] + x[17] >= 1)
    m.Equation(x[10] + x[13] + x[16] >= 1)
    m.Equation(x[11] + x[14] + x[17] >= 1)
    m.Equation(x[12] + x[15] + x[18] >= 1)
    m.Equation(x[20] + x[21] + x[22] >= 1)
    m.Equation(x[19] + x[21] + x[23] >= 1)
    m.Equation(x[19] + x[20] + x[24] >= 1)
    m.Equation(x[23] + x[24] + x[25] >= 1)
    m.Equation(x[0] + x[22] + x[24] >= 1)
    m.Equation(x[22] + x[23] + x[26] >= 1)
    m.Equation(x[0] + x[19] + x[26] >= 1)
    m.Equation(x[20] + x[25] + x[26] >= 1)
    m.Equation(x[0] + x[21] + x[25] >= 1)
    m.Equation(x[19] + x[22] + x[25] >= 1)
    m.Equation(x[0] + x[20] + x[23] >= 1)
    m.Equation(x[21] + x[24] + x[26] >= 1)
    m.Equation(x[1] + x[10] + x[19] >= 1)
    m.Equation(x[1] + x[11] + x[24] >= 1)
    m.Equation(x[1] + x[12] + x[23] >= 1)
    m.Equation(x[1] + x[13] + x[25] >= 1)
    m.Equation(x[1] + x[14] + x[21] >= 1)
    m.Equation(x[1] + x[15] + x[20] >= 1)
    m.Equation(x[1] + x[16] + x[22] >= 1)
    m.Equation(x[1] + x[17] + x[26] >= 1)
    m.Equation(x[0] + x[1] + x[18] >= 1)
    m.Equation(x[2] + x[10] + x[24] >= 1)
    m.Equation(x[2] + x[11] + x[20] >= 1)
    m.Equation(x[2] + x[12] + x[22] >= 1)
    m.Equation(x[2] + x[13] + x[21] >= 1)
    m.Equation(x[0] + x[2] + x[14] >= 1)
    m.Equation(x[2] + x[15] + x[19] >= 1)
    m.Equation(x[2] + x[16] + x[26] >= 1)
    m.Equation(x[2] + x[17] + x[23] >= 1)
    m.Equation(x[2] + x[18] + x[25] >= 1)
    m.Equation(x[3] + x[10] + x[23] >= 1)
    m.Equation(x[3] + x[11] + x[22] >= 1)
    m.Equation(x[3] + x[12] + x[21] >= 1)
    m.Equation(x[3] + x[13] + x[20] >= 1)
    m.Equation(x[3] + x[14] + x[19] >= 1)
    m.Equation(x[3] + x[15] + x[26] >= 1)
    m.Equation(x[0] + x[3] + x[16] >= 1)
    m.Equation(x[3] + x[17] + x[25] >= 1)
    m.Equation(x[3] + x[18] + x[24] >= 1)
    m.Equation(x[4] + x[10] + x[25] >= 1)
    m.Equation(x[4] + x[11] + x[21] >= 1)
    m.Equation(x[4] + x[12] + x[20] >= 1)
    m.Equation(x[4] + x[13] + x[22] >= 1)
    m.Equation(x[4] + x[14] + x[26] >= 1)
    m.Equation(x[0] + x[4] + x[15] >= 1)
    m.Equation(x[4] + x[16] + x[19] >= 1)
    m.Equation(x[4] + x[17] + x[24] >= 1)
    m.Equation(x[4] + x[18] + x[23] >= 1)
    m.Equation(x[5] + x[10] + x[21] >= 1)
    m.Equation(x[0] + x[5] + x[11] >= 1)
    m.Equation(x[5] + x[12] + x[19] >= 1)
    m.Equation(x[5] + x[13] + x[26] >= 1)
    m.Equation(x[5] + x[14] + x[23] >= 1)
    m.Equation(x[5] + x[15] + x[25] >= 1)
    m.Equation(x[5] + x[16] + x[24] >= 1)
    m.Equation(x[5] + x[17] + x[20] >= 1)
    m.Equation(x[5] + x[18] + x[22] >= 1)
    m.Equation(x[6] + x[10] + x[20] >= 1)
    m.Equation(x[6] + x[11] + x[19] >= 1)
    m.Equation(x[6] + x[12] + x[26] >= 1)
    m.Equation(x[0] + x[6] + x[13] >= 1)
    m.Equation(x[6] + x[14] + x[25] >= 1)
    m.Equation(x[6] + x[15] + x[24] >= 1)
    m.Equation(x[6] + x[16] + x[23] >= 1)
    m.Equation(x[6] + x[17] + x[22] >= 1)
    m.Equation(x[6] + x[18] + x[21] >= 1)
    m.Equation(x[7] + x[10] + x[22] >= 1)
    m.Equation(x[7] + x[11] + x[26] >= 1)
    m.Equation(x[0] + x[7] + x[12] >= 1)
    m.Equation(x[7] + x[13] + x[19] >= 1)
    m.Equation(x[7] + x[14] + x[24] >= 1)
    m.Equation(x[7] + x[15] + x[23] >= 1)
    m.Equation(x[7] + x[16] + x[25] >= 1)
    m.Equation(x[7] + x[17] + x[21] >= 1)
    m.Equation(x[7] + x[18] + x[20] >= 1)
    m.Equation(x[8] + x[10] + x[26] >= 1)
    m.Equation(x[8] + x[11] + x[23] >= 1)
    m.Equation(x[8] + x[12] + x[25] >= 1)
    m.Equation(x[8] + x[13] + x[24] >= 1)
    m.Equation(x[8] + x[14] + x[20] >= 1)
    m.Equation(x[8] + x[15] + x[22] >= 1)
    m.Equation(x[8] + x[16] + x[21] >= 1)
    m.Equation(x[0] + x[8] + x[17] >= 1)
    m.Equation(x[8] + x[18] + x[19] >= 1)
    m.Equation(x[0] + x[9] + x[10] >= 1)
    m.Equation(x[9] + x[11] + x[25] >= 1)
    m.Equation(x[9] + x[12] + x[24] >= 1)
    m.Equation(x[9] + x[13] + x[23] >= 1)
    m.Equation(x[9] + x[14] + x[22] >= 1)
    m.Equation(x[9] + x[15] + x[21] >= 1)
    m.Equation(x[9] + x[16] + x[20] >= 1)
    m.Equation(x[9] + x[17] + x[19] >= 1)
    m.Equation(x[9] + x[18] + x[26] >= 1)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13]
        + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25]
        + x[26] >= 13)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13]
        + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25]
        + x[26] <= 16)
    m.Minimize(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13]
        + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25]
        + x[26])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
