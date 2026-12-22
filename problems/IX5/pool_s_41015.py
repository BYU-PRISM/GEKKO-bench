"""pool_s_41015

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  52 variables (11 integer), 32 equations, 26 slacks
Model:        26 variables, 32 constraints (6 equalities), 92 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -254.900875337, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41015.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=38.905))
    x.append(m.Var(0, lb=0, ub=36.859))
    x.append(m.Var(0, lb=0, ub=35.237))
    x.append(m.Var(0, lb=0, ub=33.954))
    x.append(m.Var(0, lb=0, ub=29.158))
    x.append(m.Var(1.9915, lb=0.899, ub=3.084))
    x.append(m.Var(2.7904999999999998, lb=0.725, ub=4.856))
    x.append(m.Var(1.9915, lb=0.899, ub=3.084))
    x.append(m.Var(2.7904999999999998, lb=0.725, ub=4.856))
    x.append(m.Var(0, lb=0, ub=38.193))
    x.append(m.Var(0, lb=0, ub=15.435))
    x.append(m.Var(0, lb=0, ub=27.856))
    x.append(m.Var(0, lb=0, ub=38.834))
    x.append(m.Var(0, lb=0, ub=23.305))
    x.append(m.Var(0, lb=0, ub=27.293))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    m.Equation(3.084*x[9] + 2.317*x[12] - x[5]*(x[0] + x[1]) == 0)
    m.Equation(1.581*x[9] + 0.725*x[12] - x[6]*(x[0] + x[1]) == 0)
    m.Equation(3.084*x[10] + 0.899*x[11] - x[7]*(x[2] + x[3] + x[4]) == 0)
    m.Equation(1.581*x[10] + 2.806*x[11] - x[8]*(x[2] + x[3] + x[4]) == 0)
    m.Equation(x[5]*x[0] - 1.867*x[0] - 1.867*x[2] - 0.7270000000000001*x[13] + x[7]*x[2] <= 0)
    m.Equation(2.772*x[13] - 2.084*x[0] - 2.084*x[2] + x[6]*x[0] + x[8]*x[2] <= 0)
    m.Equation(x[5]*x[1] - 2.604*x[1] - 2.604*x[3] + x[7]*x[3] <= 0)
    m.Equation(x[6]*x[1] - 1.011*x[1] - 1.011*x[3] + x[8]*x[3] <= 0)
    m.Equation(x[7]*x[4] - 0.966*x[4] - 0.06699999999999995*x[14] <= 0)
    m.Equation(x[8]*x[4] - 2.986*x[4] - 0.18000000000000016*x[14] <= 0)
    m.Equation(x[9] - 38.193*x[15] <= 0)
    m.Equation(x[10] - 15.435*x[16] <= 0)
    m.Equation(x[11] - 27.856*x[17] <= 0)
    m.Equation(x[12] - 38.834*x[18] <= 0)
    m.Equation(x[0] - 38.905*x[19] <= 0)
    m.Equation(x[1] - 36.859*x[20] <= 0)
    m.Equation(x[2] - 35.237*x[21] <= 0)
    m.Equation(x[3] - 33.954*x[22] <= 0)
    m.Equation(x[4] - 29.158*x[23] <= 0)
    m.Equation(x[13] - 23.305*x[24] <= 0)
    m.Equation(x[14] - 27.293*x[25] <= 0)
    m.Equation(x[9] + x[10] <= 12.664)
    m.Equation(x[13] <= 10.001)
    m.Equation(x[11] + x[14] <= 25.681)
    m.Equation(x[12] <= 22.776)
    m.Equation(x[0] + x[2] + x[13] <= 32.218)
    m.Equation(x[1] + x[3] <= 13.105)
    m.Equation(x[4] + x[14] <= 10.001)
    m.Equation(x[9] - x[0] - x[1] + x[12] == 0)
    m.Equation(x[10] - x[2] - x[3] - x[4] + x[11] == 0)
    m.Equation(x[9] + x[12] <= 30.521)
    m.Equation(x[10] + x[11] <= 25.25)
    m.Minimize(7.187*x[9] - 12.952*x[0] - 13.661*x[1] - 12.952*x[2] - 13.661*x[3] - 13.789*x[4] + 7.187*x[10]
        + 7.11*x[11] + 8.005*x[12] - 7.282*x[13] - 6.678999999999999*x[14] + 19.123*x[15] + 2.693*x[16]
        + 2.985*x[17] + 2.615*x[18] + 11.322*x[19] + 24.443*x[20] + 14.253*x[21] + 4.389*x[22]
        + 21.355*x[23] + 2.064*x[24] + 9.004*x[25])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
