"""ex9_2_7

Set:          X2, MINLPLib
Application:  bilevel program written with its optimality conditions
Type:         NLP, minimize
Solver size:  10 variables (0 integer), 9 equations, 0 slacks
Model:        10 variables, 9 constraints (9 equalities), 17 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    17.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex9_2_7.nl
Also in:      N5/ex9_2_1, N5/ex9_2_7
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=20) for _ in range(8)]
    x += [m.Var(0, lb=0) for _ in range(2)]
    m.Equation(x[0]*x[4] == 0)
    m.Equation(x[1]*x[5] == 0)
    m.Equation(x[2]*x[6] == 0)
    m.Equation(x[3]*x[7] == 0)
    m.Equation(x[0] - 3*x[8] + x[9] == -3)
    m.Equation(x[1] + x[8] - 0.5*x[9] == 4)
    m.Equation(x[2] + x[8] + x[9] == 7)
    m.Equation(x[3] - x[9] == 0)
    m.Equation(x[4] - 0.5*x[5] + x[6] - x[7] - 1.5*x[8] + 2*x[9] == 2)
    m.Minimize((x[8] - 5)*(x[8] - 5) + (2*x[9] + 1)*(2*x[9] + 1))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
