"""pool_s_41017

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  54 variables (10 integer), 36 equations, 28 slacks
Model:        26 variables, 36 constraints (8 equalities), 95 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -250.612068653, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41017.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=61.361))
    x.append(m.Var(0, lb=0, ub=32.016))
    x.append(m.Var(0, lb=0, ub=16.435))
    x.append(m.Var(0, lb=0, ub=25.624))
    x.append(m.Var(3.3305, lb=2.484, ub=4.177))
    x.append(m.Var(2.068, lb=0.622, ub=3.514))
    x.append(m.Var(2.9429999999999996, lb=1.142, ub=4.744))
    x.append(m.Var(3.3305, lb=2.484, ub=4.177))
    x.append(m.Var(2.068, lb=0.622, ub=3.514))
    x.append(m.Var(2.9429999999999996, lb=1.142, ub=4.744))
    x.append(m.Var(0, lb=0, ub=42.3))
    x.append(m.Var(0, lb=0, ub=35.003))
    x.append(m.Var(0, lb=0, ub=39.795))
    x.append(m.Var(0, lb=0, ub=29.394))
    x.append(m.Var(0, lb=0, ub=37.848))
    x.append(m.Var(0, lb=0, ub=29.244))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    m.Equation(4.177*x[10] + 3.575*x[12] + 2.484*x[13] - x[4]*x[0] == 0)
    m.Equation(2.188*x[10] + 3.514*x[12] + 3.462*x[13] - x[5]*x[0] == 0)
    m.Equation(2.281*x[10] + 4.744*x[12] + 3.839*x[13] - x[6]*x[0] == 0)
    m.Equation(4.177*x[11] + 3.085*x[14] - x[7]*(x[1] + x[2] + x[3]) == 0)
    m.Equation(2.188*x[11] + 0.622*x[14] - x[8]*(x[1] + x[2] + x[3]) == 0)
    m.Equation(2.281*x[11] + 1.142*x[14] - x[9]*(x[1] + x[2] + x[3]) == 0)
    m.Equation(0.5409999999999995*x[15] - 3.636*x[1] + x[7]*x[1] <= 0)
    m.Equation(0.7990000000000002*x[15] - 1.389*x[1] + x[8]*x[1] <= 0)
    m.Equation(0.6160000000000001*x[15] - 1.665*x[1] + x[9]*x[1] <= 0)
    m.Equation(x[7]*x[2] - 3.916*x[2] <= 0)
    m.Equation(x[8]*x[2] - 1.429*x[2] <= 0)
    m.Equation(x[9]*x[2] - 1.795*x[2] <= 0)
    m.Equation(x[4]*x[0] - 4.106*x[0] - 4.106*x[3] + x[7]*x[3] <= 0)
    m.Equation(x[5]*x[0] - 2.301*x[0] - 2.301*x[3] + x[8]*x[3] <= 0)
    m.Equation(x[6]*x[0] - 2.858*x[0] - 2.858*x[3] + x[9]*x[3] <= 0)
    m.Equation(x[10] - 42.3*x[16] <= 0)
    m.Equation(x[11] - 35.003*x[17] <= 0)
    m.Equation(x[12] - 39.795*x[18] <= 0)
    m.Equation(x[13] - 29.394*x[19] <= 0)
    m.Equation(x[14] - 37.848*x[20] <= 0)
    m.Equation(x[0] - 61.361*x[21] <= 0)
    m.Equation(x[1] - 32.016*x[22] <= 0)
    m.Equation(x[2] - 16.435*x[23] <= 0)
    m.Equation(x[3] - 25.624*x[24] <= 0)
    m.Equation(x[15] - 29.244*x[25] <= 0)
    m.Equation(x[10] + x[11] + x[15] <= 41.719)
    m.Equation(x[12] <= 10.001)
    m.Equation(x[13] <= 10.001)
    m.Equation(x[14] <= 10.001)
    m.Equation(x[1] + x[15] <= 10.001)
    m.Equation(x[2] <= 10.001)
    m.Equation(x[0] + x[3] <= 68.891)
    m.Equation(x[10] - x[0] + x[12] + x[13] == 0)
    m.Equation(x[11] - x[1] - x[2] - x[3] + x[14] == 0)
    m.Equation(x[10] + x[12] + x[13] <= 45.257)
    m.Equation(x[11] + x[14] <= 18.828)
    m.Minimize(5.333*x[10] - 10.53*x[0] - 13.463*x[1] - 11.505*x[2] - 10.53*x[3] + 5.333*x[11] + 3.446*x[12]
        + 5.183*x[13] + 8.405*x[14] - 8.129999999999999*x[15] + 9.728*x[16] + 5.274*x[17] + 14.928*x[18]
        + 5.349*x[19] + 23.577*x[20] + 6.185*x[21] + 14.079*x[22] + 9.526*x[23] + 13.422*x[24]
        + 23.721*x[25])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
