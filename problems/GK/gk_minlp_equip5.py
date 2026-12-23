"""gk_minlp_equip5

Set:          GK, Gekko models written for solver development
Application:  convex fixed-charge equipment selection
Type:         MIQP, minimize
Solver size:  16 variables (5 integer), 6 equations, 6 slacks
Model:        10 variables, 6 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convex; mixed binary; inequality constraints only
Reference:    65.0, optimal (model author (HiGHS or exact value))
Checked:      model equals the source; same answer
Source:       gk_minlp_equip5.apm
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(1, lb=0, ub=1, integer=integer))
    x.append(m.Var(6, lb=0, ub=20))
    x.append(m.Var(1, lb=0, ub=1, integer=integer))
    x.append(m.Var(6, lb=0, ub=20))
    x.append(m.Var(1, lb=0, ub=1, integer=integer))
    x.append(m.Var(6, lb=0, ub=20))
    x.append(m.Var(1, lb=0, ub=1, integer=integer))
    x.append(m.Var(6, lb=0, ub=20))
    x.append(m.Var(1, lb=0, ub=1, integer=integer))
    x.append(m.Var(6, lb=0, ub=20))
    m.Equation(x[1] + x[3] + x[5] + x[7] + x[9] >= 30)
    m.Equation(x[1] - 20*x[0] <= 0)
    m.Equation(x[3] - 20*x[2] <= 0)
    m.Equation(x[5] - 20*x[4] <= 0)
    m.Equation(x[7] - 20*x[6] <= 0)
    m.Equation(x[9] - 20*x[8] <= 0)
    m.Minimize(10*x[0] + 15*x[2] + 20*x[4] + 25*x[6] + 12*x[8] + 0.1*(x[1]*x[1]) + 0.08*(x[3]*x[3]) + 0.09*(x[5]*x[5])
        + 0.12*(x[7]*x[7]) + 0.11*(x[9]*x[9]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
