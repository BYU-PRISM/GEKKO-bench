"""pooling_haverly2stp

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         NLP, minimize
Solver size:  22 variables (0 integer), 18 equations, 8 slacks
Model:        14 variables, 18 constraints (10 equalities), 40 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -600.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       pooling_haverly2stp.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=800) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=600))
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=1) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=600))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=600))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=600))
    x.append(m.Var(0, lb=0, ub=200))
    m.Equation(x[10] - x[4]*x[2] == 0)
    m.Equation(x[11] - x[4]*x[3] == 0)
    m.Equation(x[12] - x[5]*x[2] == 0)
    m.Equation(x[13] - x[5]*x[3] == 0)
    m.Equation(x[10] - x[6]*x[0] == 0)
    m.Equation(x[11] - x[7]*x[0] == 0)
    m.Equation(x[12] - x[6]*x[1] == 0)
    m.Equation(x[13] - x[7]*x[1] == 0)
    m.Equation(x[10] + x[11] <= 800)
    m.Equation(x[12] + x[13] <= 800)
    m.Equation(x[8] + x[9] <= 800)
    m.Equation(x[10] + x[11] + x[12] + x[13] <= 800)
    m.Equation(x[8] + x[10] + x[12] <= 600)
    m.Equation(x[9] + x[11] + x[13] <= 200)
    m.Equation(0.5*x[10] - 0.5*x[8] - 1.5*x[12] <= 0)
    m.Equation(0.5*x[9] + 1.5*x[11] - 0.5*x[13] <= 0)
    m.Equation(x[4] + x[5] == 1)
    m.Equation(x[6] + x[7] == 1)
    m.Minimize(x[8] - 5*x[9] - 3*x[10] - 9*x[11] + 7*x[12] + x[13])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
