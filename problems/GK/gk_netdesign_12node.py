"""gk_netdesign_12node

Set:          GK, Gekko models written for solver development
Application:  fixed-charge network design 12 nodes / 22 arcs, D=40
Type:         MILP, minimize
Solver size:  63 variables (21 integer), 33 equations, 21 slacks
Model:        42 variables, 33 constraints (12 equalities), 0 linear or quadratic nonzeros
Features:     mixed binary
Reference:    535.0, optimal (model author (HiGHS or exact value))
Checked:      model equals the source; same answer
Source:       gk_netdesign_12node.apm
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=37))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=49))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=74))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=39))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=74))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=21))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=43))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=38))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=72))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=80))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    m.Equation(x[0] - 50*x[1] <= 0)
    m.Equation(x[2] - 50*x[3] <= 0)
    m.Equation(x[4] - 50*x[5] <= 0)
    m.Equation(x[6] - 50*x[7] <= 0)
    m.Equation(x[8] - 50*x[9] <= 0)
    m.Equation(x[10] - 50*x[11] <= 0)
    m.Equation(x[12] - 50*x[13] <= 0)
    m.Equation(x[14] - 50*x[15] <= 0)
    m.Equation(x[16] - 50*x[17] <= 0)
    m.Equation(x[18] - 50*x[19] <= 0)
    m.Equation(x[20] - 50*x[21] <= 0)
    m.Equation(x[22] - 37*x[23] <= 0)
    m.Equation(x[24] - 49*x[25] <= 0)
    m.Equation(x[26] - 74*x[27] <= 0)
    m.Equation(x[28] - 39*x[29] <= 0)
    m.Equation(x[30] - 74*x[31] <= 0)
    m.Equation(x[32] - 21*x[33] <= 0)
    m.Equation(x[34] - 43*x[35] <= 0)
    m.Equation(x[36] - 38*x[37] <= 0)
    m.Equation(x[38] - 72*x[39] <= 0)
    m.Equation(x[40] - 80*x[41] <= 0)
    m.Equation(x[0] + x[22] == 40)
    m.Equation(x[2] - x[0] == 0)
    m.Equation(x[4] - x[2] == 0)
    m.Equation(x[28] - x[22] + x[30] - x[4] + x[6] == 0)
    m.Equation(x[8] - x[6] == 0)
    m.Equation(x[40] - x[8] + x[10] == 0)
    m.Equation(x[32] - x[10] + x[12] == 0)
    m.Equation(x[26] - x[12] + x[14] == 0)
    m.Equation(x[36] + x[38] - x[14] + x[16] == 0)
    m.Equation(x[24] - x[26] - x[28] - x[32] + x[34] - x[40] - x[16] + x[18] == 0)
    m.Equation(x[20] - x[30] - x[36] - x[18] == 0)
    m.Equation(-x[20] - x[24] - x[34] - x[38] == -40)
    m.Minimize(4*x[0] + 4*x[20] + 4*x[22] + 4*x[24] + 4*x[26] + 4*x[28] + 4*x[30] + 4*x[32] + 4*x[34] + 4*x[36]
        + 4*x[38] + 4*x[2] + 4*x[40] + 4*x[4] + 4*x[6] + 4*x[8] + 4*x[10] + 4*x[12] + 4*x[14] + 4*x[16]
        + 4*x[18] + 4*x[1] + 7*x[21] + 7*x[23] + 5*x[25] + 8*x[27] + 8*x[29] + 3*x[31] + 4*x[33] + 3*x[35]
        + 3*x[37] + 3*x[39] + 4*x[3] + 7*x[41] + 6*x[5] + 5*x[7] + 6*x[9] + 7*x[11] + 6*x[13] + 9*x[15]
        + 4*x[17] + 5*x[19])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
