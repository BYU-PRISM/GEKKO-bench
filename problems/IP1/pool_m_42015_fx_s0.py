"""pool_m_42015_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  52 variables (0 integer), 34 equations, 25 slacks
Model:        27 variables, 34 constraints (9 equalities), 114 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -1681.17989937, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_m_42015_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=125.387))
    x.append(m.Var(0, lb=0, ub=91.91))
    x.append(m.Var(0, lb=0, ub=24.299))
    x.append(m.Var(0, lb=0, ub=26.058))
    x.append(m.Var(3.0500000000000003, lb=1.123, ub=4.977))
    x.append(m.Var(2.4859999999999998, lb=0.606, ub=4.366))
    x.append(m.Var(3.0500000000000003, lb=1.123, ub=4.977))
    x.append(m.Var(2.4859999999999998, lb=0.606, ub=4.366))
    x.append(m.Var(3.0500000000000003, lb=1.123, ub=4.977))
    x.append(m.Var(2.4859999999999998, lb=0.606, ub=4.366))
    x.append(m.Var(0, lb=0, ub=45.931))
    x.append(m.Var(0, lb=0, ub=34.097))
    x.append(m.Var(0, lb=0, ub=39.886))
    x.append(m.Var(0, lb=0, ub=37.467))
    x.append(m.Var(0, lb=0, ub=35.757))
    x.append(m.Var(0, lb=0, ub=36.619))
    x.append(m.Var(0, lb=0, ub=35.598))
    x.append(m.Var(0, lb=0, ub=24.215))
    x.append(m.Var(0, lb=0, ub=48.954))
    x.append(m.Var(0, lb=0, ub=29.053))
    x.append(m.Var(0, lb=0, ub=20.432))
    x.append(m.Var(0, lb=0, ub=24.628))
    x.append(m.Var(0, lb=0, ub=19.157))
    x.append(m.Var(0, lb=0, ub=27.693))
    x.append(m.Var(0, lb=0, ub=16.138))
    x.append(m.Var(0, lb=0, ub=15.438))
    x.append(m.Var(0, lb=0, ub=21.954))
    m.Equation(3.928*x[12] + 3.328*x[13] + 1.93*x[15] + 1.123*x[16] - x[4]*x[0] == 0)
    m.Equation(4.302*x[12] + 0.606*x[13] + 4.366*x[15] + 4.07*x[16] - x[5]*x[0] == 0)
    m.Equation(2.75*x[10] + 1.768*x[11] + 4.977*x[18] - x[6]*x[1] == 0)
    m.Equation(3.671*x[10] + 3.919*x[11] + 4.276*x[18] - x[7]*x[1] == 0)
    m.Equation(3.328*x[14] + 1.123*x[17] - x[8]*(x[2] + x[3]) == 0)
    m.Equation(0.606*x[14] + 4.07*x[17] - x[9]*(x[2] + x[3]) == 0)
    m.Equation(0.5470000000000002*x[19] - 2.203*x[2] - 0.43499999999999983*x[20] + x[8]*x[2] <= 0)
    m.Equation(0.129*x[20] - 3.79*x[2] - 0.11900000000000022*x[19] + x[9]*x[2] <= 0)
    m.Equation(x[4]*x[0] - 2.951*x[0] - 2.951*x[1] - 1.828*x[24] + x[6]*x[1] <= 0)
    m.Equation(x[5]*x[0] - 4.21*x[0] - 4.21*x[1] - 0.13999999999999968*x[24] + x[7]*x[1] <= 0)
    m.Equation(x[8]*x[3] - 2.339*x[3] <= 0)
    m.Equation(x[9]*x[3] - 3.594*x[3] <= 0)
    m.Equation(x[10] + x[19] <= 68.602)
    m.Equation(x[11] + x[20] + x[21] <= 58.869)
    m.Equation(x[12] + x[22] <= 57.489)
    m.Equation(x[13] + x[14] + x[23] <= 40.261)
    m.Equation(x[15] <= 27.181)
    m.Equation(x[16] + x[17] + x[24] + x[25] <= 80.946)
    m.Equation(x[18] + x[26] <= 42.558)
    m.Equation(x[2] + x[19] + x[20] <= 48.8)
    m.Equation(x[0] + x[1] + x[24] <= 223.644)
    m.Equation(x[21] + x[22] <= 50.43)
    m.Equation(x[23] + x[25] + x[26] <= 36.333)
    m.Equation(x[3] <= 26.416)
    m.Equation(x[12] - x[0] + x[13] + x[15] + x[16] == 0)
    m.Equation(x[10] - x[1] + x[11] + x[18] == 0)
    m.Equation(x[14] - x[2] - x[3] + x[17] == 0)
    m.Equation(x[12] + x[13] + x[15] + x[16] <= 133.906)
    m.Equation(x[10] + x[11] + x[18] <= 121.554)
    m.Equation(x[14] + x[17] <= 29.39)
    m.Equation(1.1059999999999999*x[22] - 1.054*x[21] <= 0)
    m.Equation(-(0.47599999999999953*x[21]) - 0.09299999999999997*x[22] <= 0)
    m.Equation(1.1270000000000002*x[26] - 0.5220000000000002*x[23] - 2.7270000000000003*x[25] <= 0)
    m.Equation(1.201*x[25] - 2.2630000000000003*x[23] + 1.4069999999999996*x[26] <= 0)
    m.Minimize(4.762*x[10] - 10.385*x[0] - 10.385*x[1] - 10.862*x[2] - 10.783*x[3] + 5.558*x[11] + 3.795*x[12]
        + 7.031*x[13] + 7.031*x[14] + 5.195*x[15] + 6.343*x[16] + 6.343*x[17] + 2.521*x[18]
        - 6.1000000000000005*x[19] - 5.304*x[20] - 4.9510000000000005*x[21] - 6.714*x[22]
        - 2.1670000000000007*x[23] - 4.042*x[24] - 2.8550000000000004*x[25] - 6.6770000000000005*x[26] + 301.51800000000003)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
