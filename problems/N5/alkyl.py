"""alkyl

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  alkylation process
Type:         NLP, minimize
Solver size:  14 variables (0 integer), 7 equations, 0 slacks
Model:        14 variables, 7 constraints (7 equalities), 14 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints; nonlinear constraints
Reference:    -1.76500311324, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       alkyl.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(3.048, lb=0, ub=5))
    x.append(m.Var(0.928, lb=0.9, ub=0.95))
    x.append(m.Var(1.745, lb=0, ub=2))
    x.append(m.Var(1.1, lb=0, ub=1.2))
    x.append(m.Var(0.893, lb=0.85, ub=0.93))
    x.append(m.Var(8, lb=3, ub=12))
    x.append(m.Var(3.6, lb=1.2, ub=4))
    x.append(m.Var(1.45, lb=1.45, ub=1.62))
    x += [m.Var(1, lb=0.99, ub=1.01010101010101) for _ in range(2)]
    x.append(m.Var(1, lb=0.9, ub=1.11111111111111))
    x.append(m.Var(1, lb=0.99, ub=1.01010101010101))
    x.append(m.Var(1.2, lb=0, ub=1.6))
    x.append(m.Var(1.974, lb=0, ub=2))
    m.Equation(0.98*x[3] - x[4]*(0.01*(x[0]*x[6]) + x[3]) == 0)
    m.Equation(10*x[12] + x[13] - x[2]*x[5] == 0)
    m.Equation(x[0]*x[8] - x[2]*(0.13167*x[5] - 0.0067*(x[5]*x[5]) + 1.12) == 0)
    m.Equation(x[1]*x[9] - 0.325*x[4] - 0.010980000000000002*x[5] + 0.00038*(x[5]*x[5]) == 0.57425)
    m.Equation(22.2*x[7] + x[6]*x[10] == 35.82)
    m.Equation(x[7]*x[11] - 3*x[1] == -1.33)
    m.Equation(x[0] - 0.819672131147541*x[2] - 0.819672131147541*x[13] == 0)
    m.Minimize(5.04*x[2] + x[3] + 0.35*x[12] + 3.36*x[13] - 6.3*(x[0]*x[1]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
