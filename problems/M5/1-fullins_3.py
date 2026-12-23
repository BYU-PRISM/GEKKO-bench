"""1-fullins_3

Set:          M5, HiGHS and SCIP regression instances
Application:  graph coloring
Type:         MILP, minimize
Solver size:  132 variables (31 integer), 101 equations, 101 slacks
Model:        31 variables, 101 constraints (0 equalities), 231 linear or quadratic nonzeros
Features:     pure binary; inequality constraints only; no objective (feasibility)
Reference:    0.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       1-FullIns_3.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(31)]
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13]
        + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25]
        + x[26] + x[27] + x[28] + x[29] - 30*x[30] <= 0)
    m.Equation(x[0] + x[1] <= 1)
    m.Equation(x[0] + x[3] <= 1)
    m.Equation(x[0] + x[10] <= 1)
    m.Equation(x[0] + x[12] <= 1)
    m.Equation(x[1] + x[2] <= 1)
    m.Equation(x[1] + x[9] <= 1)
    m.Equation(x[1] + x[11] <= 1)
    m.Equation(x[2] + x[5] <= 1)
    m.Equation(x[2] + x[7] <= 1)
    m.Equation(x[2] + x[10] <= 1)
    m.Equation(x[2] + x[14] <= 1)
    m.Equation(x[2] + x[16] <= 1)
    m.Equation(x[3] + x[4] <= 1)
    m.Equation(x[3] + x[7] <= 1)
    m.Equation(x[3] + x[9] <= 1)
    m.Equation(x[3] + x[13] <= 1)
    m.Equation(x[3] + x[16] <= 1)
    m.Equation(x[4] + x[6] <= 1)
    m.Equation(x[4] + x[8] <= 1)
    m.Equation(x[4] + x[12] <= 1)
    m.Equation(x[4] + x[15] <= 1)
    m.Equation(x[4] + x[17] <= 1)
    m.Equation(x[5] + x[6] <= 1)
    m.Equation(x[5] + x[8] <= 1)
    m.Equation(x[5] + x[11] <= 1)
    m.Equation(x[5] + x[15] <= 1)
    m.Equation(x[5] + x[17] <= 1)
    m.Equation(x[6] + x[7] <= 1)
    m.Equation(x[6] + x[8] <= 1)
    m.Equation(x[6] + x[13] <= 1)
    m.Equation(x[6] + x[14] <= 1)
    m.Equation(x[6] + x[16] <= 1)
    m.Equation(x[6] + x[17] <= 1)
    m.Equation(x[7] + x[8] <= 1)
    m.Equation(x[7] + x[11] <= 1)
    m.Equation(x[7] + x[12] <= 1)
    m.Equation(x[7] + x[15] <= 1)
    m.Equation(x[7] + x[17] <= 1)
    m.Equation(x[8] + x[13] <= 1)
    m.Equation(x[8] + x[14] <= 1)
    m.Equation(x[8] + x[15] <= 1)
    m.Equation(x[8] + x[16] <= 1)
    m.Equation(x[9] + x[19] <= 1)
    m.Equation(x[9] + x[21] <= 1)
    m.Equation(x[9] + x[28] <= 1)
    m.Equation(x[10] + x[18] <= 1)
    m.Equation(x[10] + x[20] <= 1)
    m.Equation(x[10] + x[28] <= 1)
    m.Equation(x[11] + x[19] <= 1)
    m.Equation(x[11] + x[23] <= 1)
    m.Equation(x[11] + x[25] <= 1)
    m.Equation(x[11] + x[28] <= 1)
    m.Equation(x[12] + x[18] <= 1)
    m.Equation(x[12] + x[22] <= 1)
    m.Equation(x[12] + x[25] <= 1)
    m.Equation(x[12] + x[28] <= 1)
    m.Equation(x[13] + x[21] <= 1)
    m.Equation(x[13] + x[24] <= 1)
    m.Equation(x[13] + x[26] <= 1)
    m.Equation(x[13] + x[28] <= 1)
    m.Equation(x[14] + x[20] <= 1)
    m.Equation(x[14] + x[24] <= 1)
    m.Equation(x[14] + x[26] <= 1)
    m.Equation(x[14] + x[28] <= 1)
    m.Equation(x[15] + x[22] <= 1)
    m.Equation(x[15] + x[23] <= 1)
    m.Equation(x[15] + x[25] <= 1)
    m.Equation(x[15] + x[26] <= 1)
    m.Equation(x[15] + x[28] <= 1)
    m.Equation(x[16] + x[20] <= 1)
    m.Equation(x[16] + x[21] <= 1)
    m.Equation(x[16] + x[24] <= 1)
    m.Equation(x[16] + x[26] <= 1)
    m.Equation(x[16] + x[28] <= 1)
    m.Equation(x[17] + x[22] <= 1)
    m.Equation(x[17] + x[23] <= 1)
    m.Equation(x[17] + x[24] <= 1)
    m.Equation(x[17] + x[25] <= 1)
    m.Equation(x[17] + x[28] <= 1)
    m.Equation(x[18] + x[27] <= 1)
    m.Equation(x[18] + x[29] <= 1)
    m.Equation(x[19] + x[27] <= 1)
    m.Equation(x[19] + x[29] <= 1)
    m.Equation(x[20] + x[27] <= 1)
    m.Equation(x[20] + x[29] <= 1)
    m.Equation(x[21] + x[27] <= 1)
    m.Equation(x[21] + x[29] <= 1)
    m.Equation(x[22] + x[27] <= 1)
    m.Equation(x[22] + x[29] <= 1)
    m.Equation(x[23] + x[27] <= 1)
    m.Equation(x[23] + x[29] <= 1)
    m.Equation(x[24] + x[27] <= 1)
    m.Equation(x[24] + x[29] <= 1)
    m.Equation(x[25] + x[27] <= 1)
    m.Equation(x[25] + x[29] <= 1)
    m.Equation(x[26] + x[27] <= 1)
    m.Equation(x[26] + x[29] <= 1)
    m.Equation(x[27] + x[28] <= 1)
    m.Equation(x[27] + x[29] <= 1)
    m.Equation(x[28] + x[29] <= 1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
