"""flugplinf

Set:          M3, MIPLIB 2017 collection, easy part
Application:  application not documented by the source
Type:         MILP, minimize
Solver size:  31 variables (11 integer), 19 equations, 13 slacks
Model:        18 variables, 19 constraints (6 equalities), 82 linear or quadratic nonzeros
Features:     infeasible; mixed integer
Reference:    infeasible (MIPLIB 2017 .solu file)
Checked:      model equals the source; infeasible, as the source
Source:       flugplinf.mps.gz
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=18, integer=integer))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(57, lb=57, ub=75, integer=integer))
    x.append(m.Var(0, lb=0, ub=18, integer=integer))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(57, lb=57, ub=75, integer=integer))
    x.append(m.Var(0, lb=0, ub=18, integer=integer))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(57, lb=57, ub=75, integer=integer))
    x.append(m.Var(0, lb=0, ub=18, integer=integer))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(57, lb=57, ub=75, integer=integer))
    x.append(m.Var(0, lb=0, ub=18, integer=integer))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(57, lb=57, ub=75, integer=integer))
    x.append(m.Var(0, lb=0, ub=18, integer=integer))
    x.append(m.Var(0, lb=0))
    m.Equation(x[0] == 60)
    m.Equation(150*x[0] - 100*x[1] + x[2] >= 8000)
    m.Equation(x[2] - 20*x[0] <= 0)
    m.Equation(0.9*x[0] + x[1] - x[3] == 0)
    m.Equation(150*x[3] - 100*x[4] + x[5] >= 9000)
    m.Equation(x[5] - 20*x[3] <= 0)
    m.Equation(0.9*x[3] + x[4] - x[6] == 0)
    m.Equation(150*x[6] - 100*x[7] + x[8] >= 8000)
    m.Equation(x[8] - 20*x[6] <= 0)
    m.Equation(0.9*x[6] + x[7] - x[9] == 0)
    m.Equation(150*x[9] - 100*x[10] + x[11] >= 10000)
    m.Equation(x[11] - 20*x[9] <= 0)
    m.Equation(0.9*x[9] + x[10] - x[12] == 0)
    m.Equation(150*x[12] - 100*x[13] + x[14] >= 9000)
    m.Equation(x[14] - 20*x[12] <= 0)
    m.Equation(0.9*x[12] + x[13] - x[15] == 0)
    m.Equation(150*x[15] - 100*x[16] + x[17] >= 12000)
    m.Equation(x[17] - 20*x[15] <= 0)
    m.Equation(2700*x[0] + 1500*x[1] + 30*x[2] + 2700*x[3] + 1500*x[4] + 30*x[5] + 2700*x[6] + 1500*x[7] + 30*x[8]
        + 2700*x[9] + 1500*x[10] + 30*x[11] + 2700*x[12] + 1500*x[13] + 30*x[14] + 2700*x[15] + 1500*x[16]
        + 30*x[17] <= 1200000)
    m.Minimize(2700*x[0] + 1500*x[1] + 30*x[2] + 2700*x[3] + 1500*x[4] + 30*x[5] + 2700*x[6] + 1500*x[7] + 30*x[8]
        + 2700*x[9] + 1500*x[10] + 30*x[11] + 2700*x[12] + 1500*x[13] + 30*x[14] + 2700*x[15] + 1500*x[16]
        + 30*x[17])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
