"""gk_netdesign_7node

Set:          GK, Gekko models written for solver development
Application:  fixed-charge network design, 7 nodes / 12 arcs, D=35
Type:         MILP, minimize
Solver size:  36 variables (12 integer), 19 equations, 12 slacks
Model:        24 variables, 19 constraints (7 equalities), 0 linear or quadratic nonzeros
Features:     mixed binary
Reference:    447.0, optimal (model author (HiGHS or exact value))
Checked:      model equals the source; same answer
Source:       gk_netdesign_7node.apm
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=60))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=60))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=40))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=40))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=30))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=30))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=70))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=15))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    m.Equation(x[0] - 60*x[1] <= 0)
    m.Equation(x[2] - 60*x[3] <= 0)
    m.Equation(x[4] - 40*x[5] <= 0)
    m.Equation(x[6] - 40*x[7] <= 0)
    m.Equation(x[8] - 30*x[9] <= 0)
    m.Equation(x[10] - 50*x[11] <= 0)
    m.Equation(x[12] - 50*x[13] <= 0)
    m.Equation(x[14] - 30*x[15] <= 0)
    m.Equation(x[16] - 70*x[17] <= 0)
    m.Equation(x[18] - 25*x[19] <= 0)
    m.Equation(x[20] - 25*x[21] <= 0)
    m.Equation(x[22] - 15*x[23] <= 0)
    m.Equation(x[0] + x[2] == 35)
    m.Equation(x[22] - x[0] + x[4] + x[8] == 0)
    m.Equation(x[6] - x[2] + x[14] == 0)
    m.Equation(x[10] - x[4] - x[6] + x[18] == 0)
    m.Equation(x[20] - x[8] + x[12] - x[14] == 0)
    m.Equation(x[16] - x[10] - x[12] == 0)
    m.Equation(-x[20] - x[22] - x[16] - x[18] == -35)
    m.Minimize(4*x[0] + 7*x[20] + 10*x[22] + 3*x[2] + 5*x[4] + 2*x[6] + 6*x[8] + 4*x[10] + 3*x[12] + 5*x[14] + 3*x[16]
        + 8*x[18] + 6*x[1] + 6*x[21] + 3*x[23] + 8*x[3] + 4*x[5] + 5*x[7] + 3*x[9] + 5*x[11] + 7*x[13]
        + 4*x[15] + 9*x[17] + 5*x[19])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
