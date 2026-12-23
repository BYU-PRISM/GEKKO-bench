"""pool_s_41016

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  55 variables (12 integer), 33 equations, 27 slacks
Model:        28 variables, 33 constraints (6 equalities), 102 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -401.467666788, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41016.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=25.312))
    x.append(m.Var(0, lb=0, ub=31.08))
    x.append(m.Var(0, lb=0, ub=24.111))
    x.append(m.Var(0, lb=0, ub=22.606))
    x.append(m.Var(0, lb=0, ub=98.72))
    x.append(m.Var(0, lb=0, ub=36.494))
    x.append(m.Var(2.6905, lb=1.555, ub=3.826))
    x.append(m.Var(3.301, lb=1.847, ub=4.755))
    x.append(m.Var(2.6905, lb=1.555, ub=3.826))
    x.append(m.Var(3.301, lb=1.847, ub=4.755))
    x.append(m.Var(0, lb=0, ub=34.452))
    x.append(m.Var(0, lb=0, ub=37.053))
    x.append(m.Var(0, lb=0, ub=44.797))
    x.append(m.Var(0, lb=0, ub=24.367))
    x.append(m.Var(0, lb=0, ub=33.253))
    x.append(m.Var(0, lb=0, ub=33.989))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    m.Equation(2.833*x[10] + 1.555*x[13] - x[6]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(1.847*x[10] + 4.755*x[13] - x[7]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(2.833*x[11] + 1.816*x[12] + 1.555*x[14] + 3.826*x[15] - x[8]*(x[3] + x[4] + x[5]) == 0)
    m.Equation(1.847*x[11] + 3.121*x[12] + 4.755*x[14] + 3.03*x[15] - x[9]*(x[3] + x[4] + x[5]) == 0)
    m.Equation(x[6]*x[0] - 2.673*x[0] - 2.673*x[3] + x[8]*x[3] <= 0)
    m.Equation(x[7]*x[0] - 2.816*x[0] - 2.816*x[3] + x[9]*x[3] <= 0)
    m.Equation(x[6]*x[1] - 2.264*x[1] - 2.264*x[4] + x[8]*x[4] <= 0)
    m.Equation(x[7]*x[1] - 3.484*x[1] - 3.484*x[4] + x[9]*x[4] <= 0)
    m.Equation(x[6]*x[2] - 2.585*x[2] - 2.585*x[5] + x[8]*x[5] <= 0)
    m.Equation(x[7]*x[2] - 3.061*x[2] - 3.061*x[5] + x[9]*x[5] <= 0)
    m.Equation(x[10] - 34.452*x[16] <= 0)
    m.Equation(x[11] - 37.053*x[17] <= 0)
    m.Equation(x[12] - 44.797*x[18] <= 0)
    m.Equation(x[13] - 24.367*x[19] <= 0)
    m.Equation(x[14] - 33.253*x[20] <= 0)
    m.Equation(x[15] - 33.989*x[21] <= 0)
    m.Equation(x[0] - 25.312*x[22] <= 0)
    m.Equation(x[1] - 31.08*x[23] <= 0)
    m.Equation(x[2] - 24.111*x[24] <= 0)
    m.Equation(x[3] - 22.606*x[25] <= 0)
    m.Equation(x[4] - 98.72*x[26] <= 0)
    m.Equation(x[5] - 36.494*x[27] <= 0)
    m.Equation(x[10] + x[11] <= 35.273)
    m.Equation(x[12] <= 28.855)
    m.Equation(x[13] + x[14] <= 35.128)
    m.Equation(x[15] <= 10.701)
    m.Equation(x[0] + x[3] <= 10.001)
    m.Equation(x[1] + x[4] <= 122.96)
    m.Equation(x[2] + x[5] <= 10.001)
    m.Equation(x[10] - x[0] - x[1] - x[2] + x[13] == 0)
    m.Equation(x[11] - x[3] - x[4] - x[5] + x[12] + x[14] + x[15] == 0)
    m.Equation(x[10] + x[13] <= 15.837)
    m.Equation(x[11] + x[12] + x[14] + x[15] <= 111.027)
    m.Minimize(7*x[10] - 11.83*x[0] - 10.732*x[1] - 10.94*x[2] - 11.83*x[3] - 10.732*x[4] - 10.94*x[5] + 7*x[11]
        + 6.003*x[12] + 5.016*x[13] + 5.016*x[14] + 5.046*x[15] + 12.808*x[16] + 23.426*x[17]
        + 20.564*x[18] + 21.069*x[19] + 17.949*x[20] + 10.679*x[21] + 16.345*x[22] + 11.522*x[23]
        + 10.186*x[24] + 6.962*x[25] + 23.055*x[26] + 14.028*x[27])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
