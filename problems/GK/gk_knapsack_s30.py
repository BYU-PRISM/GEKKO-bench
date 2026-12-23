"""gk_knapsack_s30

Set:          GK, Gekko models written for solver development
Application:  seeded 0/1 knapsack, 30 items
Type:         MILP, maximize
Solver size:  31 variables (30 integer), 1 equation, 1 slack
Model:        30 variables, 1 constraint (0 equalities), 0 linear or quadratic nonzeros
Features:     pure binary; inequality constraints only
Reference:    1091.0, optimal (model author (HiGHS or exact value))
Checked:      model equals the source; same answer
Source:       gk_knapsack_s30.apm
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(30)]
    m.Equation(17*x[0] + 21*x[10] + 24*x[11] + 22*x[12] + 13*x[13] + 9*x[14] + 22*x[15] + 33*x[16] + 39*x[17]
        + 25*x[18] + 13*x[19] + 30*x[1] + 23*x[20] + 7*x[21] + 28*x[22] + 8*x[23] + 40*x[24] + 34*x[25]
        + 40*x[26] + 17*x[27] + 31*x[28] + 16*x[29] + 25*x[2] + 17*x[3] + 16*x[4] + 9*x[5] + 18*x[6]
        + 17*x[7] + 27*x[8] + 10*x[9] <= 260)
    m.Maximize(27*x[0] + 96*x[10] + 31*x[11] + 49*x[12] + 10*x[13] + 94*x[14] + 36*x[15] + 22*x[16] + 93*x[17]
        + 40*x[18] + 53*x[19] + 84*x[1] + 90*x[20] + 58*x[21] + 43*x[22] + 19*x[23] + 84*x[24] + 75*x[25]
        + 83*x[26] + 89*x[27] + 13*x[28] + 19*x[29] + 17*x[2] + 52*x[3] + 54*x[4] + 48*x[5] + 21*x[6]
        + 94*x[7] + 94*x[8] + 91*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
