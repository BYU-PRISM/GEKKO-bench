"""mathopt4

Set:          X2, MINLPLib
Application:  Test Problem
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 2 equations, 1 slack
Model:        2 variables, 2 constraints (1 equalities), 2 linear or quadratic nonzeros
Features:     nonconvex; nonlinear constraints; functions: trigonometric
Reference:    0.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       mathopt4.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=-10, ub=10) for _ in range(2)]
    m.Equation(x[0] - 100*m.sin(2*x[0] + 3*x[1]) - 10*x[1] == 0)
    m.Equation(x[0] + x[1] <= 2)
    m.Minimize((2*x[0]**2 - x[1]**2)**2 + (x[1] - 6*x[0]**2)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
