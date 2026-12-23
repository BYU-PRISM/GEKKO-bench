"""ex9_1_8

Set:          X2, MINLPLib
Application:  bilevel program written with its optimality conditions
Type:         NLP, minimize
Solver size:  15 variables (0 integer), 12 equations, 1 slack
Model:        14 variables, 12 constraints (11 equalities), 22 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -3.25, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex9_1_8.nl
Also in:      N5/ex9_1_10, N5/ex9_1_8
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(14)]
    m.Equation(x[5]*x[0] == 0)
    m.Equation(x[6]*x[1] == 0)
    m.Equation(x[7]*x[2] == 0)
    m.Equation(x[8]*x[3] == 0)
    m.Equation(x[9]*x[4] == 0)
    m.Equation(x[10] + x[11] <= 2)
    m.Equation(x[0] - 2*x[10] + x[12] - x[13] == -2.5)
    m.Equation(x[1] + x[10] - 3*x[11] + x[13] == 2)
    m.Equation(x[2] - x[12] == 0)
    m.Equation(x[3] - x[13] == 0)
    m.Equation(x[5] - x[7] == 4)
    m.Equation(x[5] + x[6] - x[8] == -1)
    m.Minimize(x[11] - 2*x[10] + 0.5*x[12])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
