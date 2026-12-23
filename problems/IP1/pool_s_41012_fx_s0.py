"""pool_s_41012_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  22 variables (0 integer), 17 equations, 11 slacks
Model:        11 variables, 17 constraints (6 equalities), 39 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -537.429223908, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_s_41012_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=44.773))
    x.append(m.Var(0, lb=0, ub=83.289))
    x.append(m.Var(3.3930000000000002, lb=2.04, ub=4.746))
    x.append(m.Var(3.1005000000000003, lb=1.366, ub=4.835))
    x.append(m.Var(3.3930000000000002, lb=2.04, ub=4.746))
    x.append(m.Var(3.1005000000000003, lb=1.366, ub=4.835))
    x.append(m.Var(0, lb=0, ub=35.822))
    x.append(m.Var(0, lb=0, ub=28.295))
    x.append(m.Var(0, lb=0, ub=34.1))
    x.append(m.Var(0, lb=0, ub=40.638))
    x.append(m.Var(0, lb=0, ub=30.327))
    m.Equation(4.746*x[6] + 3.563*x[8] - x[2]*x[0] == 0)
    m.Equation(4.835*x[6] + 2.293*x[8] - x[3]*x[0] == 0)
    m.Equation(4.746*x[7] + 3.563*x[9] - x[4]*x[1] == 0)
    m.Equation(4.835*x[7] + 2.293*x[9] - x[5]*x[1] == 0)
    m.Equation(x[2]*x[0] - 4.25*x[0] - 4.25*x[1] + x[4]*x[1] <= 0)
    m.Equation(x[3]*x[0] - 3.252*x[0] - 3.252*x[1] + x[5]*x[1] <= 0)
    m.Equation(x[6] + x[7] <= 41.286)
    m.Equation(x[8] + x[9] <= 60.181)
    m.Equation(x[10] <= 10.001)
    m.Equation(x[0] + x[1] <= 105.22)
    m.Equation(x[10] <= 12.866)
    m.Equation(x[6] - x[0] + x[8] == 0)
    m.Equation(x[7] - x[1] + x[9] == 0)
    m.Equation(x[6] + x[8] <= 44.938)
    m.Equation(x[7] + x[9] <= 51.966)
    m.Equation(-(0.9980000000000002*x[10]) <= 0)
    m.Equation(-(0.5569999999999999*x[10]) <= 0)
    m.Minimize(1.904*x[6] - 9.914*x[0] - 9.914*x[1] + 1.904*x[7] + 5.347*x[8] + 5.347*x[9] - 5.1579999999999995*x[10] + 81.034)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
