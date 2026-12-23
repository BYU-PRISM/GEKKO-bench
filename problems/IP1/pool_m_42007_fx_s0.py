"""pool_m_42007_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  59 variables (0 integer), 42 equations, 30 slacks
Model:        29 variables, 42 constraints (12 equalities), 131 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -1638.84706634, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_m_42007_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=103.424))
    x.append(m.Var(0, lb=0, ub=110.908))
    x.append(m.Var(0, lb=0, ub=142.636))
    x.append(m.Var(0, lb=0, ub=18.874))
    x.append(m.Var(0, lb=0, ub=32.907))
    x.append(m.Var(2.4065, lb=0.672, ub=4.141))
    x.append(m.Var(2.7510000000000003, lb=1.012, ub=4.49))
    x.append(m.Var(3.3205, lb=1.8, ub=4.841))
    x.append(m.Var(2.4065, lb=0.672, ub=4.141))
    x.append(m.Var(2.7510000000000003, lb=1.012, ub=4.49))
    x.append(m.Var(3.3205, lb=1.8, ub=4.841))
    x.append(m.Var(2.4065, lb=0.672, ub=4.141))
    x.append(m.Var(2.7510000000000003, lb=1.012, ub=4.49))
    x.append(m.Var(3.3205, lb=1.8, ub=4.841))
    x.append(m.Var(0, lb=0, ub=31.522))
    x.append(m.Var(0, lb=0, ub=32.566))
    x.append(m.Var(0, lb=0, ub=40.791))
    x.append(m.Var(0, lb=0, ub=30.487))
    x.append(m.Var(0, lb=0, ub=37.716))
    x.append(m.Var(0, lb=0, ub=35.761))
    x.append(m.Var(0, lb=0, ub=25.835))
    x.append(m.Var(0, lb=0, ub=31.944))
    x.append(m.Var(0, lb=0, ub=16.459))
    x.append(m.Var(0, lb=0, ub=41.731))
    x.append(m.Var(0, lb=0, ub=25.696))
    x.append(m.Var(0, lb=0, ub=18.711))
    x.append(m.Var(0, lb=0, ub=20.564))
    x.append(m.Var(0, lb=0, ub=25.601))
    x.append(m.Var(0, lb=0, ub=25.185))
    m.Equation(4.141*x[20] + 3.915*x[21] + 0.672*x[22] - x[5]*x[0] == 0)
    m.Equation(4.49*x[20] + 2.969*x[21] + 1.904*x[22] - x[6]*x[0] == 0)
    m.Equation(2.491*x[20] + 4.064*x[21] + 4.841*x[22] - x[7]*x[0] == 0)
    m.Equation(3.264*x[14] + 0.789*x[16] + 1.379*x[18] + 3.532*x[24] - x[8]*x[1] == 0)
    m.Equation(1.012*x[14] + 3.681*x[16] + 1.09*x[18] + 3.659*x[24] - x[9]*x[1] == 0)
    m.Equation(2.623*x[14] + 1.8*x[16] + 4.047*x[18] + 4.747*x[24] - x[10]*x[1] == 0)
    m.Equation(3.264*x[15] + 0.789*x[17] + 1.379*x[19] + 0.672*x[23] - x[11]*(x[2] + x[3] + x[4]) == 0)
    m.Equation(1.012*x[15] + 3.681*x[17] + 1.09*x[19] + 1.904*x[23] - x[12]*(x[2] + x[3] + x[4]) == 0)
    m.Equation(2.623*x[15] + 1.8*x[17] + 4.047*x[19] + 4.841*x[23] - x[13]*(x[2] + x[3] + x[4]) == 0)
    m.Equation(x[11]*x[2] - 1.894*x[2] - 0.5149999999999999*x[25] <= 0)
    m.Equation(x[12]*x[2] - 2.192*x[2] - 1.102*x[25] <= 0)
    m.Equation(0.5699999999999998*x[25] - 3.477*x[2] + x[13]*x[2] <= 0)
    m.Equation(1.601*x[27] - 2.54*x[1] + x[8]*x[1] <= 0)
    m.Equation(1.866*x[27] - 2.624*x[1] + x[9]*x[1] <= 0)
    m.Equation(x[10]*x[1] - 3.546*x[1] - 1.0549999999999997*x[27] <= 0)
    m.Equation(x[11]*x[3] - 1.556*x[3] <= 0)
    m.Equation(x[12]*x[3] - 3.592*x[3] <= 0)
    m.Equation(x[13]*x[3] - 3.998*x[3] <= 0)
    m.Equation(x[5]*x[0] - 3.059*x[0] - 1.6800000000000002*x[26] <= 0)
    m.Equation(x[6]*x[0] - 2.742*x[0] - 1.652*x[26] <= 0)
    m.Equation(x[7]*x[0] - 4.105*x[0] - 0.05800000000000072*x[26] <= 0)
    m.Equation(1.56*x[28] - 2.581*x[4] + x[11]*x[4] <= 0)
    m.Equation(1.245*x[28] - 3.245*x[4] + x[12]*x[4] <= 0)
    m.Equation(x[13]*x[4] - 3.167*x[4] - 0.6759999999999997*x[28] <= 0)
    m.Equation(x[14] + x[15] <= 66.618)
    m.Equation(x[16] + x[17] <= 59.921)
    m.Equation(x[18] + x[19] + x[25] + x[26] <= 119.527)
    m.Equation(x[20] + x[27] + x[28] <= 59.021)
    m.Equation(x[21] <= 25.389)
    m.Equation(x[22] + x[23] <= 47.171)
    m.Equation(x[24] <= 25.656)
    m.Equation(x[2] + x[25] <= 115.541)
    m.Equation(x[1] + x[27] <= 137.602)
    m.Equation(x[3] <= 10.001)
    m.Equation(x[0] + x[26] <= 71.628)
    m.Equation(x[4] + x[28] <= 37.167)
    m.Equation(x[20] - x[0] + x[21] + x[22] == 0)
    m.Equation(x[14] - x[1] + x[16] + x[18] + x[24] == 0)
    m.Equation(x[15] - x[2] - x[3] - x[4] + x[17] + x[19] + x[23] == 0)
    m.Equation(x[20] + x[21] + x[22] <= 89.444)
    m.Equation(x[14] + x[16] + x[18] + x[24] <= 132.056)
    m.Equation(x[15] + x[17] + x[19] + x[23] <= 128.516)
    m.Minimize(6.858*x[14] - 10.182*x[0] - 11.284*x[1] - 12.147*x[2] - 10.551*x[3] - 11.26*x[4] + 6.858*x[15]
        + 7.188*x[16] + 7.188*x[17] + 7.316*x[18] + 7.316*x[19] + 4.726*x[20] + 4.374*x[21] + 6.65*x[22]
        + 6.65*x[23] + 3.608*x[24] - 4.831*x[25] - 2.8660000000000005*x[26] - 6.558000000000001*x[27]
        - 6.534*x[28] + 227.486)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
