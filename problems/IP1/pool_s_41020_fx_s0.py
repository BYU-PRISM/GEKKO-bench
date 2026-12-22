"""pool_s_41020_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  25 variables (0 integer), 20 equations, 14 slacks
Model:        11 variables, 20 constraints (6 equalities), 38 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -232.046259113, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_s_41020_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=38.789))
    x.append(m.Var(0, lb=0, ub=22.207))
    x.append(m.Var(3.0564999999999998, lb=2.294, ub=3.819))
    x.append(m.Var(3.5825000000000005, lb=2.185, ub=4.98))
    x.append(m.Var(3.0564999999999998, lb=2.294, ub=3.819))
    x.append(m.Var(3.5825000000000005, lb=2.185, ub=4.98))
    x.append(m.Var(0, lb=0, ub=18.126))
    x.append(m.Var(0, lb=0, ub=38.007))
    x.append(m.Var(0, lb=0, ub=26.169))
    x.append(m.Var(0, lb=0, ub=38.422))
    x.append(m.Var(0, lb=0, ub=28.887))
    m.Equation(2.941*x[6] - x[2]*x[0] == 0)
    m.Equation(4.98*x[6] - x[3]*x[0] == 0)
    m.Equation(2.294*x[7] + 3.383*x[8] - x[4]*x[1] == 0)
    m.Equation(3.245*x[7] + 2.185*x[8] - x[5]*x[1] == 0)
    m.Equation(x[2]*x[0] - 2.864*x[0] - 2.864*x[1] + x[4]*x[1] <= 0)
    m.Equation(x[3]*x[0] - 4.054*x[0] - 4.054*x[1] + x[5]*x[1] <= 0)
    m.Equation(x[6] <= 15.432)
    m.Equation(x[7] + x[9] + x[10] <= 48.682)
    m.Equation(x[8] <= 10.001)
    m.Equation(x[9] <= 23.756)
    m.Equation(x[0] + x[1] <= 34.911)
    m.Equation(x[10] <= 12.092)
    m.Equation(x[6] - x[0] == 0)
    m.Equation(x[7] - x[1] + x[8] == 0)
    m.Equation(x[6] <= 29.792)
    m.Equation(x[7] + x[8] <= 31.318)
    m.Equation(-(0.31000000000000005*x[9]) <= 0)
    m.Equation(-(0.18699999999999983*x[9]) <= 0)
    m.Equation(-(0.05600000000000005*x[10]) <= 0)
    m.Equation(-(0.32299999999999995*x[10]) <= 0)
    m.Minimize(4.066*x[6] - 9.447*x[0] - 9.447*x[1] + 6.263*x[7] + 5.872*x[8] - 4.805*x[9] - 5.5120000000000005*x[10] + 97.373)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
