"""pool_s_41001

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  57 variables (11 integer), 37 equations, 29 slacks
Model:        28 variables, 37 constraints (8 equalities), 105 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -499.827548877, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41001.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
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
    x.append(m.Var(0, lb=0, ub=34.445))
    x.append(m.Var(0, lb=0, ub=22.316))
    x.append(m.Var(0, lb=0, ub=26.563))
    x.append(m.Var(0, lb=0, ub=27.521))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    m.Equation(1.937*x[10] + 2.012*x[12] + 2.348*x[14] - x[3]*x[0] == 0)
    m.Equation(1.787*x[10] + 1.241*x[12] + 2.079*x[14] - x[4]*x[0] == 0)
    m.Equation(4.828*x[10] + 4.49*x[12] + 1.936*x[14] - x[5]*x[0] == 0)
    m.Equation(0.685*x[9] + 1.937*x[11] + 2.012*x[13] - x[6]*(x[1] + x[2]) == 0)
    m.Equation(2.726*x[9] + 1.787*x[11] + 1.241*x[13] - x[7]*(x[1] + x[2]) == 0)
    m.Equation(4.67*x[9] + 4.828*x[11] + 4.49*x[13] - x[8]*(x[1] + x[2]) == 0)
    m.Equation(0.0029999999999996696*x[16] - 2.345*x[0] + x[3]*x[0] <= 0)
    m.Equation(0.2330000000000001*x[16] - 1.846*x[0] + x[4]*x[0] <= 0)
    m.Equation(x[5]*x[0] - 3.693*x[0] - 1.7570000000000001*x[16] <= 0)
    m.Equation(x[6]*x[1] - 1.343*x[1] <= 0)
    m.Equation(x[7]*x[1] - 2.557*x[1] <= 0)
    m.Equation(x[8]*x[1] - 4.913*x[1] <= 0)
    m.Equation(0.2590000000000001*x[15] - 1.678*x[2] + x[6]*x[2] <= 0)
    m.Equation(x[7]*x[2] - 2.128*x[2] - 0.3410000000000002*x[15] <= 0)
    m.Equation(x[8]*x[2] - 5.22*x[2] - 0.39199999999999946*x[15] <= 0)
    m.Equation(x[9] - 38.431*x[17] <= 0)
    m.Equation(x[10] - 24.374*x[18] <= 0)
    m.Equation(x[11] - 30.887*x[19] <= 0)
    m.Equation(x[12] - 20.086*x[20] <= 0)
    m.Equation(x[13] - 34.445*x[21] <= 0)
    m.Equation(x[14] - 22.316*x[22] <= 0)
    m.Equation(x[0] - 50.625*x[23] <= 0)
    m.Equation(x[1] - 51.767*x[24] <= 0)
    m.Equation(x[2] - 17.835*x[25] <= 0)
    m.Equation(x[15] - 26.563*x[26] <= 0)
    m.Equation(x[16] - 27.521*x[27] <= 0)
    m.Equation(x[9] <= 29.222)
    m.Equation(x[10] + x[11] + x[15] <= 64.242)
    m.Equation(x[12] + x[13] <= 10.001)
    m.Equation(x[14] + x[16] <= 22.359)
    m.Equation(x[0] + x[16] <= 60.145)
    m.Equation(x[1] <= 36.775)
    m.Equation(x[2] + x[15] <= 27.333)
    m.Equation(x[10] - x[0] + x[12] + x[14] == 0)
    m.Equation(x[9] - x[1] - x[2] + x[11] + x[13] == 0)
    m.Equation(x[10] + x[12] + x[14] <= 46.799)
    m.Equation(x[9] + x[11] + x[13] <= 53.094)
    m.Minimize(5.822*x[9] - 10.988*x[0] - 11.536*x[1] - 10.613*x[2] + 6.065*x[10] + 6.065*x[11] + 6.202*x[12]
        + 6.202*x[13] + 7.088*x[14] - 4.547999999999999*x[15] - 3.8999999999999995*x[16] + 6.768*x[17]
        + 4.764*x[18] + 19.019*x[19] + 14.925*x[20] + 19.336*x[21] + 19.041*x[22] + 8.406*x[23]
        + 9.765*x[24] + 3.311*x[25] + 13.257*x[26] + 7.623*x[27])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
