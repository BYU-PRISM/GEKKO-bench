"""pool_s_41012

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  58 variables (13 integer), 34 equations, 28 slacks
Model:        30 variables, 34 constraints (6 equalities), 110 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -537.429229626, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41012.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=44.773))
    x.append(m.Var(0, lb=0, ub=25.059))
    x.append(m.Var(0, lb=0, ub=83.289))
    x.append(m.Var(0, lb=0, ub=19.319))
    x.append(m.Var(3.3930000000000002, lb=2.04, ub=4.746))
    x.append(m.Var(3.1005000000000003, lb=1.366, ub=4.835))
    x.append(m.Var(3.3930000000000002, lb=2.04, ub=4.746))
    x.append(m.Var(3.1005000000000003, lb=1.366, ub=4.835))
    x.append(m.Var(0, lb=0, ub=35.822))
    x.append(m.Var(0, lb=0, ub=28.295))
    x.append(m.Var(0, lb=0, ub=33.836))
    x.append(m.Var(0, lb=0, ub=34.1))
    x.append(m.Var(0, lb=0, ub=40.638))
    x.append(m.Var(0, lb=0, ub=37.761))
    x.append(m.Var(0, lb=0, ub=36.353))
    x.append(m.Var(0, lb=0, ub=24.509))
    x.append(m.Var(0, lb=0, ub=30.327))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(13)]
    m.Equation(4.746*x[8] + 3.563*x[11] - x[4]*(x[0] + x[1]) == 0)
    m.Equation(4.835*x[8] + 2.293*x[11] - x[5]*(x[0] + x[1]) == 0)
    m.Equation(4.746*x[9] + 2.04*x[10] + 3.563*x[12] + 2.303*x[13] - x[6]*(x[2] + x[3]) == 0)
    m.Equation(4.835*x[9] + 2.204*x[10] + 2.293*x[12] + 1.366*x[13] - x[7]*(x[2] + x[3]) == 0)
    m.Equation(x[4]*x[0] - 4.25*x[0] - 4.25*x[2] + x[6]*x[2] <= 0)
    m.Equation(x[5]*x[0] - 3.252*x[0] - 3.252*x[2] + x[7]*x[2] <= 0)
    m.Equation(0.2600000000000007*x[14] - 4.486*x[1] + x[4]*x[1] <= 0)
    m.Equation(1.314*x[14] - 3.521*x[1] + x[5]*x[1] <= 0)
    m.Equation(0.262*x[15] - 3.301*x[3] - 0.9980000000000002*x[16] + x[6]*x[3] <= 0)
    m.Equation(0.3700000000000001*x[15] - 1.923*x[3] - 0.5569999999999999*x[16] + x[7]*x[3] <= 0)
    m.Equation(x[8] - 35.822*x[17] <= 0)
    m.Equation(x[9] - 28.295*x[18] <= 0)
    m.Equation(x[10] - 33.836*x[19] <= 0)
    m.Equation(x[11] - 34.1*x[20] <= 0)
    m.Equation(x[12] - 40.638*x[21] <= 0)
    m.Equation(x[13] - 37.761*x[22] <= 0)
    m.Equation(x[0] - 44.773*x[23] <= 0)
    m.Equation(x[1] - 25.059*x[24] <= 0)
    m.Equation(x[2] - 83.289*x[25] <= 0)
    m.Equation(x[3] - 19.319*x[26] <= 0)
    m.Equation(x[14] - 36.353*x[27] <= 0)
    m.Equation(x[15] - 24.509*x[28] <= 0)
    m.Equation(x[16] - 30.327*x[29] <= 0)
    m.Equation(x[8] + x[9] + x[14] <= 41.286)
    m.Equation(x[10] <= 10.001)
    m.Equation(x[11] + x[12] + x[15] <= 60.181)
    m.Equation(x[13] + x[16] <= 10.001)
    m.Equation(x[0] + x[2] <= 105.22)
    m.Equation(x[1] + x[14] <= 14.287)
    m.Equation(x[3] + x[15] + x[16] <= 12.866)
    m.Equation(x[8] - x[0] - x[1] + x[11] == 0)
    m.Equation(x[9] - x[2] - x[3] + x[10] + x[12] + x[13] == 0)
    m.Equation(x[8] + x[11] <= 44.938)
    m.Equation(x[9] + x[10] + x[12] + x[13] <= 51.966)
    m.Minimize(1.904*x[8] - 9.914*x[0] - 9.389*x[1] - 9.914*x[2] - 12.29*x[3] + 1.904*x[9] + 7.409*x[10] + 5.347*x[11]
        + 5.347*x[12] + 7.132*x[13] - 7.484999999999999*x[14] - 6.942999999999999*x[15]
        - 5.1579999999999995*x[16] + 3.304*x[17] + 18.407*x[18] + 21.622*x[19] + 13.415*x[20]
        + 17.878*x[21] + 20.176*x[22] + 4.969*x[23] + 23.471*x[24] + 19.762*x[25] + 17.58*x[26]
        + 6.689*x[27] + 21.305*x[28] + 3.299*x[29])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
