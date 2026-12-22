"""pool_m_42017_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  60 variables (0 integer), 42 equations, 30 slacks
Model:        30 variables, 42 constraints (12 equalities), 132 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -1381.1795817, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_m_42017_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=32.312))
    x.append(m.Var(0, lb=0, ub=18.51))
    x.append(m.Var(0, lb=0, ub=16.688))
    x.append(m.Var(0, lb=0, ub=15.928))
    x.append(m.Var(0, lb=0, ub=31.106))
    x.append(m.Var(0, lb=0, ub=52.854))
    x.append(m.Var(0, lb=0, ub=57.637))
    x.append(m.Var(2.7600000000000002, lb=0.79, ub=4.73))
    x.append(m.Var(1.8265, lb=0.731, ub=2.922))
    x.append(m.Var(2.2925, lb=1.225, ub=3.36))
    x.append(m.Var(2.7600000000000002, lb=0.79, ub=4.73))
    x.append(m.Var(1.8265, lb=0.731, ub=2.922))
    x.append(m.Var(2.2925, lb=1.225, ub=3.36))
    x.append(m.Var(2.7600000000000002, lb=0.79, ub=4.73))
    x.append(m.Var(1.8265, lb=0.731, ub=2.922))
    x.append(m.Var(2.2925, lb=1.225, ub=3.36))
    x.append(m.Var(0, lb=0, ub=29.322))
    x.append(m.Var(0, lb=0, ub=34.865))
    x.append(m.Var(0, lb=0, ub=18.372))
    x.append(m.Var(0, lb=0, ub=27.991))
    x.append(m.Var(0, lb=0, ub=25.737))
    x.append(m.Var(0, lb=0, ub=37.783))
    x.append(m.Var(0, lb=0, ub=32.335))
    x.append(m.Var(0, lb=0, ub=39.301))
    x.append(m.Var(0, lb=0, ub=28.385))
    x.append(m.Var(0, lb=0, ub=19.585))
    x.append(m.Var(0, lb=0, ub=45.123))
    x.append(m.Var(0, lb=0, ub=23.093))
    x.append(m.Var(0, lb=0, ub=36.061))
    x.append(m.Var(0, lb=0, ub=39.325))
    m.Equation(0.827*x[24] + 4.391*x[26] - x[7]*(x[0] + x[1]) == 0)
    m.Equation(1.122*x[24] + 2.922*x[26] - x[8]*(x[0] + x[1]) == 0)
    m.Equation(2.367*x[24] + 1.876*x[26] - x[9]*(x[0] + x[1]) == 0)
    m.Equation(0.827*x[25] - x[10]*(x[2] + x[3]) == 0)
    m.Equation(1.122*x[25] - x[11]*(x[2] + x[3]) == 0)
    m.Equation(2.367*x[25] - x[12]*(x[2] + x[3]) == 0)
    m.Equation(4.73*x[27] + 1.105*x[28] + 2.279*x[29] - x[13]*(x[4] + x[5] + x[6]) == 0)
    m.Equation(1.853*x[27] + 2.502*x[28] + 1.341*x[29] - x[14]*(x[4] + x[5] + x[6]) == 0)
    m.Equation(3.36*x[27] + 1.996*x[28] + 2.873*x[29] - x[15]*(x[4] + x[5] + x[6]) == 0)
    m.Equation(x[7]*x[0] - 2.203*x[0] - 1.4129999999999998*x[16] - 1.0979999999999999*x[19] <= 0)
    m.Equation(0.5659999999999998*x[19] - 1.936*x[0] - 1.205*x[16] + x[8]*x[0] <= 0)
    m.Equation(0.07400000000000007*x[19] - 1.922*x[0] - 0.6969999999999998*x[16] + x[9]*x[0] <= 0)
    m.Equation(1.158*x[21] - 2.396*x[2] - 2.396*x[4] + x[10]*x[2] + x[13]*x[4] <= 0)
    m.Equation(x[11]*x[2] - 2.046*x[2] - 2.046*x[4] - 0.6599999999999999*x[21] + x[14]*x[4] <= 0)
    m.Equation(x[12]*x[2] - 2.304*x[2] - 2.304*x[4] - 0.6499999999999999*x[21] + x[15]*x[4] <= 0)
    m.Equation(1.5499999999999998*x[22] - 2.004*x[5] - 1.214*x[17] + x[13]*x[5] <= 0)
    m.Equation(x[14]*x[5] - 1.494*x[5] - 0.763*x[17] - 0.1080000000000001*x[22] <= 0)
    m.Equation(x[15]*x[5] - 2.098*x[5] - 0.8729999999999998*x[17] - 0.44399999999999995*x[22] <= 0)
    m.Equation(x[7]*x[1] - 1.997*x[1] - 1.997*x[3] - 1.997*x[6] - 1.1700000000000002*x[18] + x[10]*x[3] + x[13]*x[6] <= 0)
    m.Equation(x[8]*x[1] - 1.797*x[1] - 1.797*x[3] - 1.797*x[6] - 0.6749999999999998*x[18] + x[11]*x[3] + x[14]*x[6] <= 0)
    m.Equation(x[9]*x[1] - 2.384*x[1] - 2.384*x[3] - 2.384*x[6] - 0.016999999999999904*x[18] + x[12]*x[3] + x[15]*x[6] <= 0)
    m.Equation(x[16] + x[17] <= 52.165)
    m.Equation(x[18] + x[24] + x[25] <= 58.924)
    m.Equation(x[26] <= 36.619)
    m.Equation(x[27] <= 17.375)
    m.Equation(x[19] + x[20] + x[28] <= 67.873)
    m.Equation(x[21] + x[22] + x[23] <= 43.408)
    m.Equation(x[29] <= 32.931)
    m.Equation(x[0] + x[16] + x[19] <= 63.693)
    m.Equation(x[2] + x[4] + x[21] <= 50.615)
    m.Equation(x[5] + x[17] + x[22] <= 71.595)
    m.Equation(x[1] + x[3] + x[6] + x[18] <= 80.447)
    m.Equation(x[20] + x[23] <= 19.617)
    m.Equation(x[24] - x[0] - x[1] + x[26] == 0)
    m.Equation(x[25] - x[2] - x[3] == 0)
    m.Equation(x[27] - x[4] - x[5] - x[6] + x[28] + x[29] == 0)
    m.Equation(x[24] + x[26] <= 53.327)
    m.Equation(x[25] <= 41.295)
    m.Equation(x[27] + x[28] + x[29] <= 136.253)
    m.Equation(0.9529999999999998*x[23] - 1.496*x[20] <= 0)
    m.Equation(0.6489999999999998*x[20] - 0.4670000000000001*x[23] <= 0)
    m.Equation(0.18700000000000006*x[20] - 0.15500000000000003*x[23] <= 0)
    m.Minimize(8.19*x[24] - 12.177*x[0] - 13.108*x[1] - 12.863*x[2] - 13.108*x[3] - 12.863*x[4] - 13.611*x[5]
        - 13.108*x[6] - 3.1820000000000004*x[16] - 4.616000000000001*x[17] - 4.918000000000001*x[18]
        - 4.199*x[19] - 5.259*x[20] - 6.074999999999999*x[21] - 6.823*x[22] - 6.449*x[23] + 8.19*x[25]
        + 5.807*x[26] + 5.245*x[27] + 7.978*x[28] + 6.85*x[29] + 209.088)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
