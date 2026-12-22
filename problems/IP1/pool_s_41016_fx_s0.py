"""pool_s_41016_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  20 variables (0 integer), 15 equations, 9 slacks
Model:        11 variables, 15 constraints (6 equalities), 40 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -401.467665, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_s_41016_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=31.08))
    x.append(m.Var(0, lb=0, ub=98.72))
    x.append(m.Var(2.6905, lb=1.555, ub=3.826))
    x.append(m.Var(3.301, lb=1.847, ub=4.755))
    x.append(m.Var(2.6905, lb=1.555, ub=3.826))
    x.append(m.Var(3.301, lb=1.847, ub=4.755))
    x.append(m.Var(0, lb=0, ub=37.053))
    x.append(m.Var(0, lb=0, ub=44.797))
    x.append(m.Var(0, lb=0, ub=24.367))
    x.append(m.Var(0, lb=0, ub=33.253))
    x.append(m.Var(0, lb=0, ub=33.989))
    m.Equation(1.555*x[8] - x[2]*x[0] == 0)
    m.Equation(4.755*x[8] - x[3]*x[0] == 0)
    m.Equation(2.833*x[6] + 1.816*x[7] + 1.555*x[9] + 3.826*x[10] - x[4]*x[1] == 0)
    m.Equation(1.847*x[6] + 3.121*x[7] + 4.755*x[9] + 3.03*x[10] - x[5]*x[1] == 0)
    m.Equation(x[2]*x[0] - 2.264*x[0] - 2.264*x[1] + x[4]*x[1] <= 0)
    m.Equation(x[3]*x[0] - 3.484*x[0] - 3.484*x[1] + x[5]*x[1] <= 0)
    m.Equation(x[6] <= 35.273)
    m.Equation(x[7] <= 28.855)
    m.Equation(x[8] + x[9] <= 35.128)
    m.Equation(x[10] <= 10.701)
    m.Equation(x[0] + x[1] <= 122.96)
    m.Equation(x[8] - x[0] == 0)
    m.Equation(x[6] - x[1] + x[7] + x[9] + x[10] == 0)
    m.Equation(x[8] <= 15.837)
    m.Equation(x[6] + x[7] + x[9] + x[10] <= 111.027)
    m.Minimize(7*x[6] - 10.732*x[0] - 10.732*x[1] + 6.003*x[7] + 5.016*x[8] + 5.016*x[9] + 5.046*x[10] + 128.264)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
