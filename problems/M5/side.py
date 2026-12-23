"""side

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  27 variables (19 integer), 8 equations, 8 slacks
Model:        19 variables, 8 constraints (0 equalities), 55 linear or quadratic nonzeros
Features:     pure binary; inequality constraints only
Reference:    2.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       Side.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(19)]
    m.Equation(80*x[1] + 60*x[6] + 53*x[7] + 53*x[8] + 46*x[9] + 38*x[10] + 40*x[11] + 40*x[12] + 40*x[13] + 40*x[14]
        + 80*x[15] + 40*x[16] >= 360)
    m.Equation(80*x[1] + 60*x[6] + 53*x[7] + 53*x[8] + 46*x[9] + 38*x[10] + 40*x[11] + 40*x[12] + 40*x[13] + 40*x[14]
        + 80*x[15] + 40*x[16] <= 380)
    m.Equation(-(26*x[8]) - 23*x[9] - 19*x[10] - 20*x[13] - 20*x[14] - 52*x[15] - 32*x[17] <= -140)
    m.Equation(-(6*x[0]) - 10*x[1] - 6*x[7] - 5*x[11] - 5*x[12] <= -16)
    m.Equation(-(2*x[2]) - x[3] - x[4] - 2*x[5] - 2*x[18] <= -3)
    m.Equation(-x[8] - x[13] - x[17] <= -2)
    m.Equation(-x[6] - x[16] <= -1)
    m.Equation(x[6] + x[17] + x[18] <= 1)
    m.Minimize(x[0] + x[1] + 2*x[2] + x[3] + x[4] + 2*x[5])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
