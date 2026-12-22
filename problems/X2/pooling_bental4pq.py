"""pooling_bental4pq

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         NLP, minimize
Solver size:  22 variables (0 integer), 16 equations, 9 slacks
Model:        13 variables, 16 constraints (7 equalities), 46 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -450.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       pooling_bental4pq.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=50) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    m.Equation(x[7] - x[0]*x[3] == 0)
    m.Equation(x[8] - x[0]*x[4] == 0)
    m.Equation(x[9] - x[1]*x[3] == 0)
    m.Equation(x[10] - x[1]*x[4] == 0)
    m.Equation(x[11] - x[2]*x[3] == 0)
    m.Equation(x[12] - x[2]*x[4] == 0)
    m.Equation(x[7] + x[8] <= 300)
    m.Equation(x[9] + x[10] <= 50)
    m.Equation(x[11] + x[12] <= 300)
    m.Equation(x[5] + x[6] <= 300)
    m.Equation(x[7] + x[8] + x[9] + x[10] + x[11] + x[12] <= 300)
    m.Equation(x[5] + x[7] + x[9] + x[11] <= 100)
    m.Equation(x[6] + x[8] + x[10] + x[12] <= 200)
    m.Equation(0.5*x[7] - 0.5*x[5] - 1.5*x[9] - 1.5*x[11] <= 0)
    m.Equation(0.5*x[6] + 1.5*x[8] - 0.5*x[10] - 0.5*x[12] <= 0)
    m.Equation(x[0] + x[1] + x[2] == 1)
    m.Minimize(x[5] - 5*x[6] - 3*x[7] - 9*x[8] + 6*x[9] + 7*x[11] + x[12])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
