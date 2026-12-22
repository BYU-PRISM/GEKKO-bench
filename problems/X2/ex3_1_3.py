"""ex3_1_3

Set:          X2, MINLPLib
Application:  quadratically constrained NLP (Floudas)
Type:         NLP, minimize
Solver size:  12 variables (0 integer), 6 equations, 6 slacks
Model:        6 variables, 6 constraints (0 equalities), 10 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; quadratic constraints
Reference:    -310.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex3_1_3.nl
Also in:      N5/ex3_1_3
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(5, lb=1, ub=5) for _ in range(2)]
    x.append(m.Var(5, lb=0))
    x.append(m.Var(1, lb=0))
    x.append(m.Var(0, lb=0, ub=6))
    x.append(m.Var(10, lb=0, ub=10))
    m.Equation(x[4] + (x[0] - 3)**2 >= 4)
    m.Equation(x[5] + (x[1] - 3)**2 >= 4)
    m.Equation(x[2] - 3*x[3] <= 2)
    m.Equation(x[3] - x[2] <= 2)
    m.Equation(x[2] + x[3] <= 6)
    m.Equation(x[2] + x[3] >= 2)
    m.Minimize(-(25*(x[2] - 2)**2) - (x[3] - 2)**2 - (x[0] - 1)**2 - (x[4] - 4)**2 - (x[1] - 1)**2 - (x[5] - 4)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
