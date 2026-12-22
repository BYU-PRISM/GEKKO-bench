"""prob10

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  4 variables (1 integer), 2 equations, 2 slacks
Model:        2 variables, 2 constraints (0 equalities), 4 linear or quadratic nonzeros
Features:     convexity not established; mixed integer; inequality constraints only; functions: trigonometric
Reference:    3.445503794, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       prob10.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=10, integer=integer))
    m.Equation(0.7*x[0] + x[1] <= 7)
    m.Equation(2.5*x[0] + x[1] <= 19)
    m.Minimize(1.1*((2*x[0] - 10)**2 + (x[1] - 5)**2) + m.sin((2*x[0] - 10)**2 + (x[1] - 5)**2))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
