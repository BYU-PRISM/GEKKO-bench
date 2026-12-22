"""prob02

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  14 variables (6 integer), 8 equations, 8 slacks
Model:        6 variables, 8 constraints (0 equalities), 21 linear or quadratic nonzeros
Features:     nonconvex; pure integer; inequality constraints only; quadratic constraints
Reference:    112235.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       prob02.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(15, lb=1, ub=100, integer=integer))
    x.append(m.Var(4, lb=1, ub=100, integer=integer))
    x.append(m.Var(2, lb=1, ub=100, integer=integer))
    x.append(m.Var(5, lb=1, ub=100, integer=integer))
    x.append(m.Var(2, lb=1, ub=100, integer=integer))
    x.append(m.Var(7, lb=1, ub=100, integer=integer))
    m.Equation(-(x[0]*x[1]) <= -60)
    m.Equation(-(x[0]*x[2]) <= -30)
    m.Equation(-(x[0]*x[3]) <= -75)
    m.Equation(-(x[0]*x[4]) <= -30)
    m.Equation(-(x[0]*x[5]) <= -100)
    m.Equation(330*x[1] + 360*x[2] + 370*x[3] + 415*x[4] + 435*x[5] <= 8000)
    m.Equation(330*x[1] + 360*x[2] + 370*x[3] + 415*x[4] + 435*x[5] >= 7700)
    m.Equation(x[1] + x[2] + x[3] + x[4] + x[5] <= 20)
    m.Minimize(8000*x[0] - 330*x[1] - 360*x[2] - 370*x[3] - 415*x[4] - 435*x[5])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
