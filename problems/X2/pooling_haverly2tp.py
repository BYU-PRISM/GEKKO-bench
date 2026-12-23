"""pooling_haverly2tp

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         NLP, minimize
Solver size:  18 variables (0 integer), 13 equations, 8 slacks
Model:        10 variables, 13 constraints (5 equalities), 34 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -600.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       pooling_haverly2tp.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=800) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=600))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=600))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=600))
    x.append(m.Var(0, lb=0, ub=200))
    m.Equation(x[4] - x[0]*x[2] == 0)
    m.Equation(x[5] - x[1]*x[2] == 0)
    m.Equation(x[6] - x[0]*x[3] == 0)
    m.Equation(x[7] - x[1]*x[3] == 0)
    m.Equation(x[4] + x[5] <= 800)
    m.Equation(x[6] + x[7] <= 800)
    m.Equation(x[8] + x[9] <= 800)
    m.Equation(x[4] + x[5] + x[6] + x[7] <= 800)
    m.Equation(x[4] + x[6] + x[8] <= 600)
    m.Equation(x[5] + x[7] + x[9] <= 200)
    m.Equation(0.5*x[4] - 1.5*x[6] - 0.5*x[8] <= 0)
    m.Equation(1.5*x[5] - 0.5*x[7] + 0.5*x[9] <= 0)
    m.Equation(x[0] + x[1] == 1)
    m.Minimize(7*x[6] - 3*x[4] - 9*x[5] + x[7] + x[8] - 5*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
