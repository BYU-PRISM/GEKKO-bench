"""pool_s_41020

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  52 variables (11 integer), 32 equations, 26 slacks
Model:        26 variables, 32 constraints (6 equalities), 92 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -232.046261744, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41020.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=29.564))
    x.append(m.Var(0, lb=0, ub=38.789))
    x.append(m.Var(0, lb=0, ub=25.057))
    x.append(m.Var(0, lb=0, ub=22.207))
    x.append(m.Var(3.0564999999999998, lb=2.294, ub=3.819))
    x.append(m.Var(3.5825000000000005, lb=2.185, ub=4.98))
    x.append(m.Var(3.0564999999999998, lb=2.294, ub=3.819))
    x.append(m.Var(3.5825000000000005, lb=2.185, ub=4.98))
    x.append(m.Var(0, lb=0, ub=36.516))
    x.append(m.Var(0, lb=0, ub=38.422))
    x.append(m.Var(0, lb=0, ub=28.887))
    x.append(m.Var(0, lb=0, ub=18.126))
    x.append(m.Var(0, lb=0, ub=24.54))
    x.append(m.Var(0, lb=0, ub=38.007))
    x.append(m.Var(0, lb=0, ub=26.169))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    m.Equation(2.941*x[11] + 2.294*x[12] - x[4]*(x[0] + x[1]) == 0)
    m.Equation(4.98*x[11] + 3.245*x[12] - x[5]*(x[0] + x[1]) == 0)
    m.Equation(2.294*x[13] + 3.383*x[14] - x[6]*(x[2] + x[3]) == 0)
    m.Equation(3.245*x[13] + 2.185*x[14] - x[7]*(x[2] + x[3]) == 0)
    m.Equation(x[4]*x[0] - 2.604*x[0] - 2.604*x[2] - 0.31000000000000005*x[9] + x[6]*x[2] <= 0)
    m.Equation(x[5]*x[0] - 3.432*x[0] - 3.432*x[2] - 0.18699999999999983*x[9] + x[7]*x[2] <= 0)
    m.Equation(x[4]*x[1] - 2.864*x[1] - 2.864*x[3] + x[6]*x[3] <= 0)
    m.Equation(x[5]*x[1] - 4.054*x[1] - 4.054*x[3] + x[7]*x[3] <= 0)
    m.Equation(x[11] - 18.126*x[15] <= 0)
    m.Equation(x[12] - 24.54*x[16] <= 0)
    m.Equation(x[13] - 38.007*x[17] <= 0)
    m.Equation(x[14] - 26.169*x[18] <= 0)
    m.Equation(x[0] - 29.564*x[19] <= 0)
    m.Equation(x[1] - 38.789*x[20] <= 0)
    m.Equation(x[2] - 25.057*x[21] <= 0)
    m.Equation(x[3] - 22.207*x[22] <= 0)
    m.Equation(x[8] - 36.516*x[23] <= 0)
    m.Equation(x[9] - 38.422*x[24] <= 0)
    m.Equation(x[10] - 28.887*x[25] <= 0)
    m.Equation(x[8] <= 10.001)
    m.Equation(x[11] <= 15.432)
    m.Equation(x[9] + x[10] + x[12] + x[13] <= 48.682)
    m.Equation(x[14] <= 10.001)
    m.Equation(x[0] + x[2] + x[9] <= 23.756)
    m.Equation(x[1] + x[3] <= 34.911)
    m.Equation(x[8] + x[10] <= 12.092)
    m.Equation(x[11] - x[0] - x[1] + x[12] == 0)
    m.Equation(x[13] - x[2] - x[3] + x[14] == 0)
    m.Equation(x[11] + x[12] <= 29.792)
    m.Equation(x[13] + x[14] <= 31.318)
    m.Equation(1.4689999999999999*x[8] - 0.05600000000000005*x[10] <= 0)
    m.Equation(0.6320000000000001*x[8] - 0.32299999999999995*x[10] <= 0)
    m.Minimize(4.066*x[11] - 11.068*x[0] - 9.447*x[1] - 11.068*x[2] - 9.447*x[3] - 7.9590000000000005*x[8]
        - 4.805*x[9] - 5.5120000000000005*x[10] + 6.263*x[12] + 6.263*x[13] + 5.872*x[14] + 22.646*x[15]
        + 18.894*x[16] + 11.156*x[17] + 7.501*x[18] + 15.705*x[19] + 7.941*x[20] + 4.864*x[21]
        + 13.3*x[22] + 13.239*x[23] + 18.357*x[24] + 16.472*x[25])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
