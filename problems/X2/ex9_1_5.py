"""ex9_1_5

Set:          X2, MINLPLib
Application:  bilevel program written with its optimality conditions
Type:         NLP, minimize
Solver size:  13 variables (0 integer), 12 equations, 0 slacks
Model:        13 variables, 12 constraints (12 equalities), 22 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    -1.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex9_1_5.nl
Also in:      N5/ex9_1_5
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(13)]
    m.Equation(x[5]*x[0] == 0)
    m.Equation(x[6]*x[1] == 0)
    m.Equation(x[7]*x[2] == 0)
    m.Equation(x[8]*x[3] == 0)
    m.Equation(x[9]*x[4] == 0)
    m.Equation(x[0] + x[10] + x[11] == 1)
    m.Equation(x[1] + x[10] + x[12] == 1)
    m.Equation(x[2] + x[11] + x[12] == 1)
    m.Equation(x[3] - x[11] == 0)
    m.Equation(x[4] - x[12] == 0)
    m.Equation(x[5] + x[7] - x[8] == 1)
    m.Equation(x[6] + x[7] - x[9] == 1)
    m.Minimize(10*x[11] - x[10] - x[12])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
