"""pool_m_42018_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  49 variables (0 integer), 34 equations, 25 slacks
Model:        24 variables, 34 constraints (9 equalities), 97 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -885.029319715, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_m_42018_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=19.737))
    x.append(m.Var(0, lb=0, ub=30.349))
    x.append(m.Var(0, lb=0, ub=30.836))
    x.append(m.Var(0, lb=0, ub=25.92))
    x.append(m.Var(0, lb=0, ub=66.723))
    x.append(m.Var(0, lb=0, ub=33.704))
    x.append(m.Var(0, lb=0, ub=69.859))
    x.append(m.Var(2.8914999999999997, lb=0.922, ub=4.861))
    x.append(m.Var(2.5395, lb=1.039, ub=4.04))
    x.append(m.Var(2.8914999999999997, lb=0.922, ub=4.861))
    x.append(m.Var(2.5395, lb=1.039, ub=4.04))
    x.append(m.Var(2.8914999999999997, lb=0.922, ub=4.861))
    x.append(m.Var(2.5395, lb=1.039, ub=4.04))
    x.append(m.Var(0, lb=0, ub=37.564))
    x.append(m.Var(0, lb=0, ub=35.739))
    x.append(m.Var(0, lb=0, ub=44.746))
    x.append(m.Var(0, lb=0, ub=33.925))
    x.append(m.Var(0, lb=0, ub=32.598))
    x.append(m.Var(0, lb=0, ub=33.092))
    x.append(m.Var(0, lb=0, ub=24.375))
    x.append(m.Var(0, lb=0, ub=15.882))
    x.append(m.Var(0, lb=0, ub=21.715))
    x.append(m.Var(0, lb=0, ub=28.534))
    x.append(m.Var(0, lb=0, ub=15.7))
    m.Equation(4.459*x[16] - x[7]*x[0] == 0)
    m.Equation(2.903*x[16] - x[8]*x[0] == 0)
    m.Equation(0.922*x[13] + 1.082*x[17] + 4.861*x[19] - x[9]*(x[1] + x[2]) == 0)
    m.Equation(1.89*x[13] + 4.04*x[17] + 3.669*x[19] - x[10]*(x[1] + x[2]) == 0)
    m.Equation(0.922*x[14] + 4.451*x[15] + 1.9*x[18] - x[11]*(x[3] + x[4] + x[5] + x[6]) == 0)
    m.Equation(1.89*x[14] + 1.039*x[15] + 1.224*x[18] - x[12]*(x[3] + x[4] + x[5] + x[6]) == 0)
    m.Equation(x[11]*x[3] - 2.916*x[3] <= 0)
    m.Equation(x[12]*x[3] - 2.599*x[3] <= 0)
    m.Equation(x[9]*x[1] - 2.489*x[1] - 2.489*x[4] + x[11]*x[4] <= 0)
    m.Equation(x[10]*x[1] - 2.52*x[1] - 2.52*x[4] + x[12]*x[4] <= 0)
    m.Equation(x[7]*x[0] - 2.682*x[0] - 2.682*x[5] - 1.5999999999999999*x[23] + x[11]*x[5] <= 0)
    m.Equation(1.9060000000000001*x[23] - 2.134*x[0] - 2.134*x[5] + x[8]*x[0] + x[12]*x[5] <= 0)
    m.Equation(1.4529999999999994*x[21] - 2.998*x[2] - 2.998*x[6] - 1.0990000000000002*x[22] + x[9]*x[2] + x[11]*x[6] <= 0)
    m.Equation(0.7809999999999997*x[22] - 2.208*x[2] - 2.208*x[6] - 1.1690000000000003*x[21] + x[10]*x[2] + x[12]*x[6] <= 0)
    m.Equation(x[13] + x[14] + x[20] <= 58.291)
    m.Equation(x[15] + x[21] <= 56.265)
    m.Equation(x[22] <= 10.001)
    m.Equation(x[16] <= 10.001)
    m.Equation(x[17] + x[23] <= 30.833)
    m.Equation(x[18] <= 25.825)
    m.Equation(x[19] <= 20.697)
    m.Equation(x[20] <= 14.075)
    m.Equation(x[3] <= 10.001)
    m.Equation(x[1] + x[4] <= 49.498)
    m.Equation(x[0] + x[5] + x[23] <= 48.804)
    m.Equation(x[2] + x[6] + x[21] + x[22] <= 87.702)
    m.Equation(x[16] - x[0] == 0)
    m.Equation(x[13] - x[1] - x[2] + x[17] + x[19] == 0)
    m.Equation(x[14] - x[3] - x[4] - x[5] - x[6] + x[15] + x[18] == 0)
    m.Equation(x[16] <= 11.962)
    m.Equation(x[13] + x[17] + x[19] <= 66.072)
    m.Equation(x[14] + x[15] + x[18] <= 99.406)
    m.Equation(-(0.43600000000000005*x[20]) <= 0)
    m.Equation(-(0.135*x[20]) <= 0)
    m.Minimize(8.884*x[13] - 12.199*x[0] - 11.836*x[1] - 12.452*x[2] - 11.61*x[3] - 11.836*x[4] - 12.199*x[5]
        - 12.452*x[6] + 8.884*x[14] + 6.473*x[15] + 4.267*x[16] + 6.182*x[17] + 8.416*x[18] + 3.132*x[19]
        - 5.651*x[20] - 5.979*x[21] - 5.83*x[22] - 6.0169999999999995*x[23] + 260.681)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
