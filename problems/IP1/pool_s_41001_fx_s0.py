"""pool_s_41001_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  33 variables (0 integer), 26 equations, 18 slacks
Model:        15 variables, 26 constraints (8 equalities), 58 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -499.827543, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_s_41001_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=50.625))
    x.append(m.Var(0, lb=0, ub=51.767))
    x.append(m.Var(0, lb=0, ub=17.835))
    x.append(m.Var(1.5165, lb=0.685, ub=2.348))
    x.append(m.Var(1.9835, lb=1.241, ub=2.726))
    x.append(m.Var(3.382, lb=1.936, ub=4.828))
    x.append(m.Var(1.5165, lb=0.685, ub=2.348))
    x.append(m.Var(1.9835, lb=1.241, ub=2.726))
    x.append(m.Var(3.382, lb=1.936, ub=4.828))
    x.append(m.Var(0, lb=0, ub=38.431))
    x.append(m.Var(0, lb=0, ub=24.374))
    x.append(m.Var(0, lb=0, ub=30.887))
    x.append(m.Var(0, lb=0, ub=20.086))
    x.append(m.Var(0, lb=0, ub=26.563))
    x.append(m.Var(0, lb=0, ub=27.521))
    m.Equation(1.937*x[10] + 2.012*x[12] - x[3]*x[0] == 0)
    m.Equation(1.787*x[10] + 1.241*x[12] - x[4]*x[0] == 0)
    m.Equation(4.828*x[10] + 4.49*x[12] - x[5]*x[0] == 0)
    m.Equation(0.685*x[9] + 1.937*x[11] - x[6]*(x[1] + x[2]) == 0)
    m.Equation(2.726*x[9] + 1.787*x[11] - x[7]*(x[1] + x[2]) == 0)
    m.Equation(4.67*x[9] + 4.828*x[11] - x[8]*(x[1] + x[2]) == 0)
    m.Equation(0.0029999999999996696*x[14] - 2.345*x[0] + x[3]*x[0] <= 0)
    m.Equation(0.2330000000000001*x[14] - 1.846*x[0] + x[4]*x[0] <= 0)
    m.Equation(x[5]*x[0] - 3.693*x[0] - 1.7570000000000001*x[14] <= 0)
    m.Equation(x[6]*x[1] - 1.343*x[1] <= 0)
    m.Equation(x[7]*x[1] - 2.557*x[1] <= 0)
    m.Equation(x[8]*x[1] - 4.913*x[1] <= 0)
    m.Equation(0.2590000000000001*x[13] - 1.678*x[2] + x[6]*x[2] <= 0)
    m.Equation(x[7]*x[2] - 2.128*x[2] - 0.3410000000000002*x[13] <= 0)
    m.Equation(x[8]*x[2] - 5.22*x[2] - 0.39199999999999946*x[13] <= 0)
    m.Equation(x[9] <= 29.222)
    m.Equation(x[10] + x[11] + x[13] <= 64.242)
    m.Equation(x[12] <= 10.001)
    m.Equation(x[14] <= 22.359)
    m.Equation(x[0] + x[14] <= 60.145)
    m.Equation(x[1] <= 36.775)
    m.Equation(x[2] + x[13] <= 27.333)
    m.Equation(x[10] - x[0] + x[12] == 0)
    m.Equation(x[9] - x[1] - x[2] + x[11] == 0)
    m.Equation(x[10] + x[12] <= 46.799)
    m.Equation(x[9] + x[11] <= 53.094)
    m.Minimize(5.822*x[9] - 10.988*x[0] - 11.536*x[1] - 10.613*x[2] + 6.065*x[10] + 6.065*x[11] + 6.202*x[12]
        - 4.547999999999999*x[13] - 3.8999999999999995*x[14] + 87.838)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
