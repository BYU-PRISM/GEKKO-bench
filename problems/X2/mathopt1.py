"""mathopt1

Set:          X2, MINLPLib
Application:  Test Problem
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 2 equations, 1 slack
Model:        2 variables, 2 constraints (1 equalities), 2 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    3.289428863e-18, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       mathopt1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(8, lb=-10, ub=20))
    x.append(m.Var(-14, lb=-15, ub=20))
    m.Equation(x[0] - x[0]*x[1] == 0)
    m.Equation(3*x[0] + 4*x[1] <= 25)
    m.Minimize(10*(x[0]**2 - x[1])**2 + (x[0] - 1)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
