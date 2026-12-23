"""pooling_bental4stp

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         NLP, minimize
Solver size:  27 variables (0 integer), 23 equations, 9 slacks
Model:        18 variables, 23 constraints (14 equalities), 54 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -450.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       pooling_bental4stp.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=300))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=300))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=1) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=50) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    m.Equation(x[12] - x[5]*x[3] == 0)
    m.Equation(x[13] - x[5]*x[4] == 0)
    m.Equation(x[14] - x[6]*x[3] == 0)
    m.Equation(x[15] - x[6]*x[4] == 0)
    m.Equation(x[16] - x[7]*x[3] == 0)
    m.Equation(x[17] - x[7]*x[4] == 0)
    m.Equation(x[12] - x[8]*x[0] == 0)
    m.Equation(x[13] - x[9]*x[0] == 0)
    m.Equation(x[14] - x[8]*x[1] == 0)
    m.Equation(x[15] - x[9]*x[1] == 0)
    m.Equation(x[16] - x[8]*x[2] == 0)
    m.Equation(x[17] - x[9]*x[2] == 0)
    m.Equation(x[12] + x[13] <= 300)
    m.Equation(x[14] + x[15] <= 50)
    m.Equation(x[16] + x[17] <= 300)
    m.Equation(x[10] + x[11] <= 300)
    m.Equation(x[12] + x[13] + x[14] + x[15] + x[16] + x[17] <= 300)
    m.Equation(x[10] + x[12] + x[14] + x[16] <= 100)
    m.Equation(x[11] + x[13] + x[15] + x[17] <= 200)
    m.Equation(0.5*x[12] - 0.5*x[10] - 1.5*x[14] - 1.5*x[16] <= 0)
    m.Equation(0.5*x[11] + 1.5*x[13] - 0.5*x[15] - 0.5*x[17] <= 0)
    m.Equation(x[5] + x[6] + x[7] == 1)
    m.Equation(x[8] + x[9] == 1)
    m.Minimize(x[10] - 5*x[11] - 3*x[12] - 9*x[13] + 6*x[14] + 7*x[16] + x[17])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
