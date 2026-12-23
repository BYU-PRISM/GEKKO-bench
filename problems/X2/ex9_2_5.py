"""ex9_2_5

Set:          X2, MINLPLib
Application:  bilevel program written with its optimality conditions
Type:         NLP, minimize
Solver size:  8 variables (0 integer), 7 equations, 0 slacks
Model:        8 variables, 7 constraints (7 equalities), 13 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    5.000000146, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex9_2_5.nl
Also in:      N5/ex9_2_5
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(6)]
    x.append(m.Var(0))
    x.append(m.Var(0, lb=0, ub=8))
    m.Equation(x[0]*x[3] == 0)
    m.Equation(x[1]*x[4] == 0)
    m.Equation(x[2]*x[5] == 0)
    m.Equation(x[0] + x[6] - 2*x[7] == 1)
    m.Equation(x[1] - 2*x[6] + x[7] == 2)
    m.Equation(x[2] + 2*x[6] + x[7] == 14)
    m.Equation(x[3] - 2*x[4] + 2*x[5] + 2*x[6] == 10)
    m.Minimize((x[7] - 3)*(x[7] - 3) + (x[6] - 2)*(x[6] - 2))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
