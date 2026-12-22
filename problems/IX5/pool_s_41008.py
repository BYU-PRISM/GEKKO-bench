"""pool_s_41008

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  49 variables (10 integer), 31 equations, 25 slacks
Model:        24 variables, 31 constraints (6 equalities), 85 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -641.012793001, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41008.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=71.038))
    x.append(m.Var(0, lb=0, ub=28.724))
    x.append(m.Var(0, lb=0, ub=50.222))
    x.append(m.Var(2.167, lb=0.52, ub=3.814))
    x.append(m.Var(3.0860000000000003, lb=1.77, ub=4.402))
    x.append(m.Var(2.167, lb=0.52, ub=3.814))
    x.append(m.Var(3.0860000000000003, lb=1.77, ub=4.402))
    x.append(m.Var(0, lb=0, ub=41.1))
    x.append(m.Var(0, lb=0, ub=29.464))
    x.append(m.Var(0, lb=0, ub=41.503))
    x.append(m.Var(0, lb=0, ub=40.29))
    x.append(m.Var(0, lb=0, ub=17.592))
    x.append(m.Var(0, lb=0, ub=20.035))
    x.append(m.Var(0, lb=0, ub=27.936))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    m.Equation(3.814*x[7] + 3.728*x[10] - x[3]*(x[0] + x[1]) == 0)
    m.Equation(1.77*x[7] + 3.617*x[10] - x[4]*(x[0] + x[1]) == 0)
    m.Equation(0.52*x[8] + 2.798*x[9] + 3.728*x[11] - x[5]*x[2] == 0)
    m.Equation(4.402*x[8] + 2.357*x[9] + 3.617*x[11] - x[6]*x[2] == 0)
    m.Equation(x[3]*x[0] - 4.081*x[0] - 0.3530000000000002*x[13] <= 0)
    m.Equation(0.669*x[13] - 2.948*x[0] + x[4]*x[0] <= 0)
    m.Equation(x[5]*x[2] - 2.175*x[2] <= 0)
    m.Equation(x[6]*x[2] - 3.151*x[2] <= 0)
    m.Equation(x[3]*x[1] - 4.098*x[1] - 0.2839999999999998*x[12] <= 0)
    m.Equation(x[4]*x[1] - 1.937*x[1] - 0.16700000000000004*x[12] <= 0)
    m.Equation(x[7] - 41.1*x[14] <= 0)
    m.Equation(x[8] - 29.464*x[15] <= 0)
    m.Equation(x[9] - 41.503*x[16] <= 0)
    m.Equation(x[10] - 40.29*x[17] <= 0)
    m.Equation(x[11] - 17.592*x[18] <= 0)
    m.Equation(x[0] - 71.038*x[19] <= 0)
    m.Equation(x[1] - 28.724*x[20] <= 0)
    m.Equation(x[2] - 50.222*x[21] <= 0)
    m.Equation(x[12] - 20.035*x[22] <= 0)
    m.Equation(x[13] - 27.936*x[23] <= 0)
    m.Equation(x[7] + x[12] <= 47.861)
    m.Equation(x[8] <= 13.082)
    m.Equation(x[9] <= 29.76)
    m.Equation(x[10] + x[11] + x[13] <= 58.523)
    m.Equation(x[0] + x[13] <= 87.74)
    m.Equation(x[2] <= 41.84)
    m.Equation(x[1] + x[12] <= 16.168)
    m.Equation(x[7] - x[0] - x[1] + x[10] == 0)
    m.Equation(x[8] - x[2] + x[9] + x[11] == 0)
    m.Equation(x[7] + x[10] <= 59.258)
    m.Equation(x[8] + x[9] + x[11] <= 48.55)
    m.Minimize(5.62*x[7] - 10.456*x[0] - 11.423*x[1] - 10.731*x[2] + 6.428*x[8] + 6.217*x[9] + 4.752*x[10]
        + 4.752*x[11] - 5.803*x[12] - 5.704*x[13] + 21.272*x[14] + 7.41*x[15] + 11.263*x[16]
        + 17.993*x[17] + 4.891*x[18] + 19.565*x[19] + 16.921*x[20] + 2.239*x[21] + 9.592*x[22]
        + 19.734*x[23])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
