"""ex9_1_1

Set:          X2, MINLPLib
Application:  bilevel program written with its optimality conditions
Type:         NLP, minimize
Solver size:  13 variables (0 integer), 12 equations, 0 slacks
Model:        13 variables, 12 constraints (12 equalities), 26 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    -13.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex9_1_1.nl
Also in:      N5/ex9_1_1
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(10)]
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0))
    m.Equation(x[5]*x[0] == 0)
    m.Equation(x[6]*x[1] == 0)
    m.Equation(x[7]*x[2] == 0)
    m.Equation(x[8]*x[3] == 0)
    m.Equation(x[9]*x[4] == 0)
    m.Equation(x[0] + x[10] + 4*x[11] - 2*x[12] == 16)
    m.Equation(x[1] + 3*x[10] - 2*x[11] + 8*x[12] == 48)
    m.Equation(x[2] + x[10] - 3*x[11] - 2*x[12] == -12)
    m.Equation(x[3] - x[10] == 0)
    m.Equation(x[4] + x[10] == 4)
    m.Equation(x[5] + 3*x[6] + x[7] - x[8] + x[9] == 1)
    m.Equation(2*x[6] - 3*x[7] == 0)
    m.Minimize(2*x[11] - 3*x[10] - x[12])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
