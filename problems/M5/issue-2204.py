"""issue-2204

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  37 variables (37 integer), 12 equations, 0 slacks
Model:        37 variables, 12 constraints (12 equalities), 77 linear or quadratic nonzeros
Features:     pure binary and integer; equality constraints only
Reference:    6.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       issue-2204.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(25)]
    x += [m.Var(0, integer=integer) for _ in range(12)]
    m.Equation(x[1] + x[2] + x[6] + x[7] - 2*x[25] == 1)
    m.Equation(x[3] + x[4] + x[8] + x[9] - 2*x[26] == 1)
    m.Equation(x[5] + x[6] + x[10] + x[11] - 2*x[27] == 0)
    m.Equation(x[7] + x[8] + x[12] + x[13] - 2*x[28] == 1)
    m.Equation(x[11] + x[12] + x[16] + x[17] - 2*x[29] == 1)
    m.Equation(x[13] + x[14] + x[18] + x[19] - 2*x[30] == 1)
    m.Equation(x[15] + x[16] + x[20] + x[21] - 2*x[31] == 0)
    m.Equation(x[17] + x[18] + x[22] + x[23] - 2*x[32] == 0)
    m.Equation(x[0] + x[1] - 2*x[33] == 0)
    m.Equation(x[21] + x[22] - 2*x[34] == 1)
    m.Equation(x[2] + x[3] - 2*x[35] == 1)
    m.Equation(x[23] + x[24] - 2*x[36] == 1)
    m.Minimize(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13]
        + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
