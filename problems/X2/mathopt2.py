"""mathopt2

Set:          X2, MINLPLib
Application:  Test Problem
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 4 equations, 2 slacks
Model:        2 variables, 4 constraints (2 equalities), 6 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    5.314966867e-35, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       mathopt2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(10))
    x.append(m.Var(-10))
    m.Equation(x[0] - x[0]*x[1] - 10*x[1] == 0)
    m.Equation(x[0] - 3*x[1] == 0)
    m.Equation(x[0] + x[1] <= 1)
    m.Equation(x[1] - x[0] <= 2)
    m.Minimize((2*x[0]**2 - x[1])**2 + (x[1] - 6*x[0]**2)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
