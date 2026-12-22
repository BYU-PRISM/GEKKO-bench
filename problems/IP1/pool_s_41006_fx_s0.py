"""pool_s_41006_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  27 variables (0 integer), 22 equations, 14 slacks
Model:        13 variables, 22 constraints (8 equalities), 46 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -509.686485794, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_s_41006_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=48.44))
    x.append(m.Var(0, lb=0, ub=49.827))
    x.append(m.Var(2.7055, lb=0.907, ub=4.504))
    x.append(m.Var(3.266, lb=2.295, ub=4.237))
    x.append(m.Var(2.5524999999999998, lb=0.795, ub=4.31))
    x.append(m.Var(2.7055, lb=0.907, ub=4.504))
    x.append(m.Var(3.266, lb=2.295, ub=4.237))
    x.append(m.Var(2.5524999999999998, lb=0.795, ub=4.31))
    x.append(m.Var(0, lb=0, ub=35.993))
    x.append(m.Var(0, lb=0, ub=39.245))
    x.append(m.Var(0, lb=0, ub=37.963))
    x.append(m.Var(0, lb=0, ub=32.412))
    x.append(m.Var(0, lb=0, ub=38.743))
    m.Equation(0.907*x[9] - x[2]*x[0] == 0)
    m.Equation(2.295*x[9] - x[3]*x[0] == 0)
    m.Equation(0.795*x[9] - x[4]*x[0] == 0)
    m.Equation(0.907*x[10] + 4.413*x[11] + 2.159*x[12] - x[5]*x[1] == 0)
    m.Equation(2.295*x[10] + 2.849*x[11] + 4.012*x[12] - x[6]*x[1] == 0)
    m.Equation(0.795*x[10] + 4.31*x[11] + 1.387*x[12] - x[7]*x[1] == 0)
    m.Equation(1.8769999999999998*x[8] - 2.627*x[0] + x[2]*x[0] <= 0)
    m.Equation(1.053*x[8] - 3.184*x[0] + x[3]*x[0] <= 0)
    m.Equation(1.0759999999999998*x[8] - 1.692*x[0] + x[4]*x[0] <= 0)
    m.Equation(x[5]*x[1] - 1.737*x[1] <= 0)
    m.Equation(x[6]*x[1] - 3.101*x[1] <= 0)
    m.Equation(x[7]*x[1] - 1.437*x[1] <= 0)
    m.Equation(x[8] <= 32.423)
    m.Equation(x[9] + x[10] <= 84.608)
    m.Equation(x[11] <= 10.001)
    m.Equation(x[12] <= 16.162)
    m.Equation(x[0] + x[8] <= 65.869)
    m.Equation(x[1] <= 54.75)
    m.Equation(x[9] - x[0] == 0)
    m.Equation(x[10] - x[1] + x[11] + x[12] == 0)
    m.Equation(x[9] <= 49.249)
    m.Equation(x[10] + x[11] + x[12] <= 55.159)
    m.Minimize(8.425*x[9] - 11.798*x[0] - 12.552*x[1] - 7.8149999999999995*x[8] + 8.425*x[10] + 4.069*x[11]
        + 6.144*x[12] + 114.256)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
