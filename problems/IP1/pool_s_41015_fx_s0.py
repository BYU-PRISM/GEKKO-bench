"""pool_s_41015_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  27 variables (0 integer), 21 equations, 15 slacks
Model:        12 variables, 21 constraints (6 equalities), 43 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -254.900875334, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_s_41015_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=38.905))
    x.append(m.Var(0, lb=0, ub=36.859))
    x.append(m.Var(0, lb=0, ub=35.237))
    x.append(m.Var(1.9915, lb=0.899, ub=3.084))
    x.append(m.Var(2.7904999999999998, lb=0.725, ub=4.856))
    x.append(m.Var(1.9915, lb=0.899, ub=3.084))
    x.append(m.Var(2.7904999999999998, lb=0.725, ub=4.856))
    x.append(m.Var(0, lb=0, ub=15.435))
    x.append(m.Var(0, lb=0, ub=27.856))
    x.append(m.Var(0, lb=0, ub=38.834))
    x.append(m.Var(0, lb=0, ub=23.305))
    x.append(m.Var(0, lb=0, ub=27.293))
    m.Equation(2.317*x[9] - x[3]*(x[0] + x[1]) == 0)
    m.Equation(0.725*x[9] - x[4]*(x[0] + x[1]) == 0)
    m.Equation(3.084*x[7] + 0.899*x[8] - x[5]*x[2] == 0)
    m.Equation(1.581*x[7] + 2.806*x[8] - x[6]*x[2] == 0)
    m.Equation(x[3]*x[0] - 1.867*x[0] - 1.867*x[2] - 0.7270000000000001*x[10] + x[5]*x[2] <= 0)
    m.Equation(2.772*x[10] - 2.084*x[0] - 2.084*x[2] + x[4]*x[0] + x[6]*x[2] <= 0)
    m.Equation(x[3]*x[1] - 2.604*x[1] <= 0)
    m.Equation(x[4]*x[1] - 1.011*x[1] <= 0)
    m.Equation(x[7] <= 12.664)
    m.Equation(x[10] <= 10.001)
    m.Equation(x[8] + x[11] <= 25.681)
    m.Equation(x[9] <= 22.776)
    m.Equation(x[0] + x[2] + x[10] <= 32.218)
    m.Equation(x[1] <= 13.105)
    m.Equation(x[11] <= 10.001)
    m.Equation(x[9] - x[0] - x[1] == 0)
    m.Equation(x[7] - x[2] + x[8] == 0)
    m.Equation(x[9] <= 30.521)
    m.Equation(x[7] + x[8] <= 25.25)
    m.Equation(-(0.06699999999999995*x[11]) <= 0)
    m.Equation(-(0.18000000000000016*x[11]) <= 0)
    m.Minimize(7.187*x[7] - 12.952*x[0] - 13.661*x[1] - 12.952*x[2] + 7.11*x[8] + 8.005*x[9] - 7.282*x[10]
        - 6.678999999999999*x[11] + 69.379)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
