"""3613

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  33 variables (33 integer), 11 equations, 0 slacks
Model:        33 variables, 11 constraints (11 equalities), 97 linear or quadratic nonzeros
Features:     pure binary; equality constraints only
Reference:    993.4375, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       3613.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(33)]
    m.Equation(x[0] + x[6] + x[10] + x[13] + x[14] + x[15] + x[16] == 1)
    m.Equation(x[6] + x[7] + x[9] + x[11] + x[17] + x[18] == 1)
    m.Equation(x[3] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] == 1)
    m.Equation(x[5] + x[13] + x[14] + x[19] + x[20] + x[21] + x[22] + x[23] == 1)
    m.Equation(x[1] + x[7] + x[12] + x[15] + x[18] + x[22] + x[24] + x[25] == 1)
    m.Equation(x[14] + x[16] + x[20] + x[25] + x[26] + x[27] == 1)
    m.Equation(x[6] + x[7] + x[19] + x[27] + x[28] + x[29] + x[30] == 1)
    m.Equation(x[2] + x[13] + x[15] + x[18] + x[19] + x[20] + x[22] + x[24] + x[29] == 1)
    m.Equation(x[8] + x[9] + x[10] + x[13] + x[15] + x[23] + x[24] + x[25] + x[29] + x[30] + x[31] == 1)
    m.Equation(x[4] + x[19] + x[20] + x[21] + x[23] + x[24] + x[27] + x[30] == 1)
    m.Equation(x[12] + x[19] + x[21] + x[27] + x[30] + x[32] == 1)
    m.Minimize(291*x[0] + 48.4375*x[1] + 198.222*x[2] + 1097*x[3] + 200*x[4] + 81*x[5] + 1008*x[6] + 914*x[7]
        + 1033*x[8] + 945*x[9] + 1126*x[10] + 999*x[11] + 875*x[12])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
