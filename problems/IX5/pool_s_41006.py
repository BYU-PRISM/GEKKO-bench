"""pool_s_41006

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  54 variables (10 integer), 36 equations, 28 slacks
Model:        26 variables, 36 constraints (8 equalities), 95 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -509.686492067, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41006.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=48.44))
    x.append(m.Var(0, lb=0, ub=26.603))
    x.append(m.Var(0, lb=0, ub=49.827))
    x.append(m.Var(2.7055, lb=0.907, ub=4.504))
    x.append(m.Var(3.266, lb=2.295, ub=4.237))
    x.append(m.Var(2.5524999999999998, lb=0.795, ub=4.31))
    x.append(m.Var(2.7055, lb=0.907, ub=4.504))
    x.append(m.Var(3.266, lb=2.295, ub=4.237))
    x.append(m.Var(2.5524999999999998, lb=0.795, ub=4.31))
    x.append(m.Var(0, lb=0, ub=32.701))
    x.append(m.Var(0, lb=0, ub=39.245))
    x.append(m.Var(0, lb=0, ub=37.963))
    x.append(m.Var(0, lb=0, ub=32.412))
    x.append(m.Var(0, lb=0, ub=38.743))
    x.append(m.Var(0, lb=0, ub=35.993))
    x.append(m.Var(0, lb=0, ub=30.018))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    m.Equation(4.504*x[9] + 0.907*x[10] - x[3]*(x[0] + x[1]) == 0)
    m.Equation(4.237*x[9] + 2.295*x[10] - x[4]*(x[0] + x[1]) == 0)
    m.Equation(2.768*x[9] + 0.795*x[10] - x[5]*(x[0] + x[1]) == 0)
    m.Equation(0.907*x[11] + 4.413*x[12] + 2.159*x[13] - x[6]*x[2] == 0)
    m.Equation(2.295*x[11] + 2.849*x[12] + 4.012*x[13] - x[7]*x[2] == 0)
    m.Equation(0.795*x[11] + 4.31*x[12] + 1.387*x[13] - x[8]*x[2] == 0)
    m.Equation(1.8769999999999998*x[14] - 2.627*x[0] - 1.7199999999999998*x[15] + x[3]*x[0] <= 0)
    m.Equation(1.053*x[14] - 3.184*x[0] - 0.8890000000000002*x[15] + x[4]*x[0] <= 0)
    m.Equation(1.0759999999999998*x[14] - 1.692*x[0] - 0.8969999999999999*x[15] + x[5]*x[0] <= 0)
    m.Equation(x[6]*x[2] - 1.737*x[2] <= 0)
    m.Equation(x[7]*x[2] - 3.101*x[2] <= 0)
    m.Equation(x[8]*x[2] - 1.437*x[2] <= 0)
    m.Equation(x[3]*x[1] - 2.976*x[1] <= 0)
    m.Equation(x[4]*x[1] - 1.936*x[1] <= 0)
    m.Equation(x[5]*x[1] - 2.298*x[1] <= 0)
    m.Equation(x[9] - 32.701*x[16] <= 0)
    m.Equation(x[10] - 39.245*x[17] <= 0)
    m.Equation(x[11] - 37.963*x[18] <= 0)
    m.Equation(x[12] - 32.412*x[19] <= 0)
    m.Equation(x[13] - 38.743*x[20] <= 0)
    m.Equation(x[0] - 48.44*x[21] <= 0)
    m.Equation(x[1] - 26.603*x[22] <= 0)
    m.Equation(x[2] - 49.827*x[23] <= 0)
    m.Equation(x[14] - 35.993*x[24] <= 0)
    m.Equation(x[15] - 30.018*x[25] <= 0)
    m.Equation(x[9] + x[14] <= 32.423)
    m.Equation(x[10] + x[11] + x[15] <= 84.608)
    m.Equation(x[12] <= 10.001)
    m.Equation(x[13] <= 16.162)
    m.Equation(x[0] + x[14] + x[15] <= 65.869)
    m.Equation(x[2] <= 54.75)
    m.Equation(x[1] <= 10.001)
    m.Equation(x[9] - x[0] - x[1] + x[10] == 0)
    m.Equation(x[11] - x[2] + x[12] + x[13] == 0)
    m.Equation(x[9] + x[10] <= 49.249)
    m.Equation(x[11] + x[12] + x[13] <= 55.159)
    m.Minimize(3.983*x[9] - 11.798*x[0] - 12.675*x[1] - 12.552*x[2] + 8.425*x[10] + 8.425*x[11] + 4.069*x[12]
        + 6.144*x[13] - 7.8149999999999995*x[14] - 3.3729999999999993*x[15] + 13.516*x[16] + 21.232*x[17]
        + 14.33*x[18] + 7.493*x[19] + 14.308*x[20] + 24.332*x[21] + 17.1*x[22] + 18.602*x[23]
        + 13.959*x[24] + 19.494*x[25])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
