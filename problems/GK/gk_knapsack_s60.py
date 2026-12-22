"""gk_knapsack_s60

Set:          GK, Gekko models written for solver development
Application:  seeded 0/1 knapsack, 60 items
Type:         MILP, maximize
Solver size:  61 variables (60 integer), 1 equation, 1 slack
Model:        60 variables, 1 constraint (0 equalities), 0 linear or quadratic nonzeros
Features:     pure binary; inequality constraints only
Reference:    2287.0, optimal (model author (HiGHS or exact value))
Checked:      model equals the source; same answer
Source:       gk_knapsack_s60.apm
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(60)]
    m.Equation(26*x[0] + 5*x[10] + 6*x[11] + 18*x[12] + 38*x[13] + 17*x[14] + 30*x[15] + 13*x[16] + 29*x[17] + 7*x[18]
        + 10*x[19] + 29*x[1] + 30*x[20] + 12*x[21] + 32*x[22] + 37*x[23] + 10*x[24] + 34*x[25] + 30*x[26]
        + 10*x[27] + 10*x[28] + 12*x[29] + 11*x[2] + 17*x[30] + 32*x[31] + 7*x[32] + 31*x[33] + 17*x[34]
        + 34*x[35] + 28*x[36] + 38*x[37] + 21*x[38] + 31*x[39] + 26*x[3] + 32*x[40] + 33*x[41] + 40*x[42]
        + 36*x[43] + 21*x[44] + 35*x[45] + 33*x[46] + 24*x[47] + 29*x[48] + 31*x[49] + 33*x[4] + 26*x[50]
        + 39*x[51] + 32*x[52] + 8*x[53] + 26*x[54] + 36*x[55] + 9*x[56] + 26*x[57] + 18*x[58] + 26*x[59]
        + 7*x[5] + 29*x[6] + 18*x[7] + 21*x[8] + 28*x[9] <= 573)
    m.Maximize(53*x[0] + 50*x[10] + 56*x[11] + 25*x[12] + 52*x[13] + 43*x[14] + 30*x[15] + 28*x[16] + 14*x[17]
        + 100*x[18] + 42*x[19] + 14*x[1] + 96*x[20] + 67*x[21] + 97*x[22] + 43*x[23] + 56*x[24] + 29*x[25]
        + 85*x[26] + 11*x[27] + 88*x[28] + 56*x[29] + 35*x[2] + 79*x[30] + 47*x[31] + 59*x[32] + 62*x[33]
        + 62*x[34] + 82*x[35] + 45*x[36] + 71*x[37] + 89*x[38] + 50*x[39] + 50*x[3] + 11*x[40] + 100*x[41]
        + 73*x[42] + 95*x[43] + 83*x[44] + 40*x[45] + 36*x[46] + 41*x[47] + 98*x[48] + 99*x[49] + 99*x[4]
        + 62*x[50] + 15*x[51] + 40*x[52] + 70*x[53] + 67*x[54] + 18*x[55] + 72*x[56] + 25*x[57] + 63*x[58]
        + 81*x[59] + 68*x[5] + 19*x[6] + 13*x[7] + 73*x[8] + 87*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
