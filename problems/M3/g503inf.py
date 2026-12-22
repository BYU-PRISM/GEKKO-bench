"""g503inf

Set:          M3, MIPLIB 2017 collection, easy part
Application:  application not documented by the source
Type:         MILP, minimize
Solver size:  79 variables (24 integer), 41 equations, 31 slacks
Model:        48 variables, 41 constraints (10 equalities), 192 linear or quadratic nonzeros
Features:     infeasible; mixed binary
Reference:    infeasible (MIPLIB 2017 .solu file)
Checked:      model equals the source; infeasible, as the source
Source:       g503inf.mps.gz
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(24)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(24)]
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] == 45)
    m.Equation(x[6] + x[7] + x[8] + x[9] + x[10] + x[11] == 35)
    m.Equation(x[12] + x[13] + x[14] + x[15] + x[16] + x[17] == 20)
    m.Equation(x[18] + x[19] + x[20] + x[21] + x[22] + x[23] == 15)
    m.Equation(x[0] + x[6] + x[12] + x[18] == 35)
    m.Equation(x[1] + x[7] + x[13] + x[19] == 30)
    m.Equation(x[2] + x[8] + x[14] + x[20] == 25)
    m.Equation(x[3] + x[9] + x[15] + x[21] == 15)
    m.Equation(x[4] + x[10] + x[16] + x[22] == 5)
    m.Equation(x[5] + x[11] + x[17] + x[23] == 5)
    m.Equation(x[0] - 35*x[24] <= 0)
    m.Equation(x[1] - 30*x[25] <= 0)
    m.Equation(x[2] - 25*x[26] <= 0)
    m.Equation(x[3] - 15*x[27] <= 0)
    m.Equation(x[4] - 5*x[28] <= 0)
    m.Equation(x[5] - 5*x[29] <= 0)
    m.Equation(x[6] - 35*x[30] <= 0)
    m.Equation(x[7] - 30*x[31] <= 0)
    m.Equation(x[8] - 25*x[32] <= 0)
    m.Equation(x[9] - 15*x[33] <= 0)
    m.Equation(x[10] - 5*x[34] <= 0)
    m.Equation(x[11] - 5*x[35] <= 0)
    m.Equation(x[12] - 20*x[36] <= 0)
    m.Equation(x[13] - 20*x[37] <= 0)
    m.Equation(x[14] - 20*x[38] <= 0)
    m.Equation(x[15] - 15*x[39] <= 0)
    m.Equation(x[16] - 5*x[40] <= 0)
    m.Equation(x[17] - 5*x[41] <= 0)
    m.Equation(x[18] - 15*x[42] <= 0)
    m.Equation(x[19] - 15*x[43] <= 0)
    m.Equation(x[20] - 15*x[44] <= 0)
    m.Equation(x[21] - 15*x[45] <= 0)
    m.Equation(x[22] - 5*x[46] <= 0)
    m.Equation(x[23] - 5*x[47] <= 0)
    m.Equation(0.69*x[0] + 0.64*x[1] + 0.71*x[2] + 0.79*x[3] + 1.7*x[4] + 2.83*x[5] + 1.01*x[6] <= 30)
    m.Equation(0.75*x[7] + 0.88*x[8] + 0.59*x[9] + 1.5*x[10] + 2.63*x[11] + 1.05*x[12] + 1.06*x[13] <= 35)
    m.Equation(1.08*x[14] + 0.64*x[15] + 1.22*x[16] + 2.37*x[17] + 1.94*x[18] + 1.5*x[19] + 1.56*x[20] <= 31)
    m.Equation(1.22*x[21] + 1.98*x[22] + 1.98*x[23] + 11*x[24] + 16*x[25] + 18*x[26] + 17*x[27] + 10*x[28] <= 28)
    m.Equation(20*x[29] + 14*x[30] + 17*x[31] + 17*x[32] + 13*x[33] + 15*x[34] + 13*x[35] + 12*x[36] <= 33)
    m.Equation(13*x[37] + 20*x[38] + 17*x[39] + 13*x[40] + 15*x[41] + 16*x[42] + 19*x[43] + 16*x[44] <= 30)
    m.Equation(11*x[45] + 15*x[46] + 12*x[47] <= 15)
    m.Minimize(0.69*x[0] + 0.64*x[1] + 0.71*x[2] + 0.79*x[3] + 1.7*x[4] + 2.83*x[5] + 1.01*x[6] + 0.75*x[7]
        + 0.88*x[8] + 0.59*x[9] + 1.5*x[10] + 2.63*x[11] + 1.05*x[12] + 1.06*x[13] + 1.08*x[14]
        + 0.64*x[15] + 1.22*x[16] + 2.37*x[17] + 1.94*x[18] + 1.5*x[19] + 1.56*x[20] + 1.22*x[21]
        + 1.98*x[22] + 1.98*x[23] + 11*x[24] + 16*x[25] + 18*x[26] + 17*x[27] + 10*x[28] + 20*x[29]
        + 14*x[30] + 17*x[31] + 17*x[32] + 13*x[33] + 15*x[34] + 13*x[35] + 12*x[36] + 13*x[37] + 20*x[38]
        + 17*x[39] + 13*x[40] + 15*x[41] + 16*x[42] + 19*x[43] + 16*x[44] + 11*x[45] + 15*x[46] + 12*x[47])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
