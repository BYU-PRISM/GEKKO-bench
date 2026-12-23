"""pooling_haverly3pq

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         NLP, minimize
Solver size:  18 variables (0 integer), 13 equations, 8 slacks
Model:        10 variables, 13 constraints (5 equalities), 34 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -750.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       pooling_haverly3pq.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    m.Equation(x[6] - x[0]*x[2] == 0)
    m.Equation(x[7] - x[0]*x[3] == 0)
    m.Equation(x[8] - x[1]*x[2] == 0)
    m.Equation(x[9] - x[1]*x[3] == 0)
    m.Equation(x[6] + x[7] <= 300)
    m.Equation(x[8] + x[9] <= 300)
    m.Equation(x[4] + x[5] <= 300)
    m.Equation(x[6] + x[7] + x[8] + x[9] <= 300)
    m.Equation(x[4] + x[6] + x[8] <= 100)
    m.Equation(x[5] + x[7] + x[9] <= 200)
    m.Equation(0.5*x[6] - 0.5*x[4] - 1.5*x[8] <= 0)
    m.Equation(0.5*x[5] + 1.5*x[7] - 0.5*x[9] <= 0)
    m.Equation(x[0] + x[1] == 1)
    m.Minimize(x[4] - 5*x[5] - 3*x[6] - 9*x[7] + 4*x[8] - 2*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
