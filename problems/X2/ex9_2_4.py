"""ex9_2_4

Set:          X2, MINLPLib
Application:  bilevel program written with its optimality conditions
Type:         NLP, minimize
Solver size:  8 variables (0 integer), 7 equations, 0 slacks
Model:        8 variables, 7 constraints (7 equalities), 12 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    0.5, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex9_2_4.nl
Also in:      N5/ex9_2_4
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=200) for _ in range(4)]
    x += [m.Var(0, lb=0) for _ in range(2)]
    x.append(m.Var(0))
    x.append(m.Var(0, lb=0))
    m.Equation(x[0]*x[2] == 0)
    m.Equation(x[1]*x[3] == 0)
    m.Equation(x[4] + x[5] - x[7] == 0)
    m.Equation(x[0] - x[4] == 0)
    m.Equation(x[1] - x[5] == 0)
    m.Equation(x[4] - x[2] + x[6] == 0)
    m.Equation(x[6] - x[3] == -1)
    m.Minimize((0.5*x[4] - 1)*(x[4] - 2) + (0.5*x[5] - 1)*(x[5] - 2))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
