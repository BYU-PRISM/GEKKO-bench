"""pool_m_42004_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  59 variables (0 integer), 42 equations, 30 slacks
Model:        29 variables, 42 constraints (12 equalities), 129 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -1366.86079823, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_m_42004_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=95.088))
    x.append(m.Var(0, lb=0, ub=36.291))
    x.append(m.Var(0, lb=0, ub=36.779))
    x.append(m.Var(0, lb=0, ub=147.602))
    x.append(m.Var(0, lb=0, ub=41.384))
    x.append(m.Var(2.5385, lb=0.534, ub=4.543))
    x.append(m.Var(2.4444999999999997, lb=0.621, ub=4.268))
    x.append(m.Var(2.6275, lb=0.765, ub=4.49))
    x.append(m.Var(2.5385, lb=0.534, ub=4.543))
    x.append(m.Var(2.4444999999999997, lb=0.621, ub=4.268))
    x.append(m.Var(2.6275, lb=0.765, ub=4.49))
    x.append(m.Var(2.5385, lb=0.534, ub=4.543))
    x.append(m.Var(2.4444999999999997, lb=0.621, ub=4.268))
    x.append(m.Var(2.6275, lb=0.765, ub=4.49))
    x.append(m.Var(0, lb=0, ub=37.577))
    x.append(m.Var(0, lb=0, ub=32.585))
    x.append(m.Var(0, lb=0, ub=29.511))
    x.append(m.Var(0, lb=0, ub=20.333))
    x.append(m.Var(0, lb=0, ub=25.504))
    x.append(m.Var(0, lb=0, ub=34.262))
    x.append(m.Var(0, lb=0, ub=20.82))
    x.append(m.Var(0, lb=0, ub=34.559))
    x.append(m.Var(0, lb=0, ub=37.553))
    x.append(m.Var(0, lb=0, ub=46.245))
    x.append(m.Var(0, lb=0, ub=37.46))
    x.append(m.Var(0, lb=0, ub=36.799))
    x.append(m.Var(0, lb=0, ub=23.952))
    x.append(m.Var(0, lb=0, ub=43.937))
    x.append(m.Var(0, lb=0, ub=34.557))
    m.Equation(2.712*x[21] + 2.755*x[22] + 1.481*x[25] - x[5]*(x[0] + x[1]) == 0)
    m.Equation(1.457*x[21] + 4.268*x[22] + 3.499*x[25] - x[6]*(x[0] + x[1]) == 0)
    m.Equation(1.264*x[21] + 1.312*x[22] + 4.49*x[25] - x[7]*(x[0] + x[1]) == 0)
    m.Equation(2.755*x[23] + 0.534*x[26] + 2.383*x[27] + 3.118*x[28] - x[8]*(x[2] + x[3]) == 0)
    m.Equation(4.268*x[23] + 3.515*x[26] + 0.837*x[27] + 3.005*x[28] - x[9]*(x[2] + x[3]) == 0)
    m.Equation(1.312*x[23] + 3.511*x[26] + 4.047*x[27] + 0.765*x[28] - x[10]*(x[2] + x[3]) == 0)
    m.Equation(4.543*x[20] + 2.755*x[24] - x[11]*x[4] == 0)
    m.Equation(0.621*x[20] + 4.268*x[24] - x[12]*x[4] == 0)
    m.Equation(3.94*x[20] + 1.312*x[24] - x[13]*x[4] == 0)
    m.Equation(x[5]*x[0] - 2.98*x[0] - 0.2679999999999998*x[16] <= 0)
    m.Equation(x[6]*x[0] - 2.915*x[0] - 1.458*x[16] <= 0)
    m.Equation(x[7]*x[0] - 1.811*x[0] - 0.5469999999999999*x[16] <= 0)
    m.Equation(0.24900000000000055*x[14] - 4.294*x[2] + x[8]*x[2] <= 0)
    m.Equation(x[9]*x[2] - 0.967*x[2] - 0.346*x[14] <= 0)
    m.Equation(0.016999999999999904*x[14] - 3.923*x[2] + x[10]*x[2] <= 0)
    m.Equation(x[8]*x[3] - 2.687*x[3] - 2.687*x[4] - 2.1529999999999996*x[18] - 0.3039999999999998*x[19] + x[11]*x[4] <= 0)
    m.Equation(1.105*x[18] - 2.41*x[3] - 2.41*x[4] - 1.5730000000000002*x[19] + x[9]*x[3] + x[12]*x[4] <= 0)
    m.Equation(0.44799999999999995*x[18] - 3.063*x[3] - 3.063*x[4] + 0.9839999999999995*x[19] + x[10]*x[3]
        + x[13]*x[4] <= 0)
    m.Equation(1.5060000000000002*x[15] - 3.037*x[1] + x[5]*x[1] <= 0)
    m.Equation(x[6]*x[1] - 2.707*x[1] - 2.086*x[15] <= 0)
    m.Equation(1.802*x[15] - 2.138*x[1] + x[7]*x[1] <= 0)
    m.Equation(x[14] + x[15] + x[20] <= 42.522)
    m.Equation(x[16] + x[17] + x[21] <= 69.833)
    m.Equation(x[22] + x[23] + x[24] <= 86.948)
    m.Equation(x[25] <= 10.001)
    m.Equation(x[18] + x[26] <= 35.264)
    m.Equation(x[19] + x[27] <= 77.347)
    m.Equation(x[28] <= 23.976)
    m.Equation(x[0] + x[16] <= 75.111)
    m.Equation(x[2] + x[14] <= 15.939)
    m.Equation(x[3] + x[4] + x[18] + x[19] <= 198.196)
    m.Equation(x[1] + x[15] <= 39.835)
    m.Equation(x[17] <= 10.001)
    m.Equation(x[21] - x[0] - x[1] + x[22] + x[25] == 0)
    m.Equation(x[23] - x[2] - x[3] + x[26] + x[27] + x[28] == 0)
    m.Equation(x[20] - x[4] + x[24] == 0)
    m.Equation(x[21] + x[22] + x[25] <= 96.822)
    m.Equation(x[23] + x[26] + x[27] + x[28] <= 102.677)
    m.Equation(x[20] + x[24] <= 54.775)
    m.Equation(-(0.4289999999999998*x[17]) <= 0)
    m.Equation(-(0.7809999999999999*x[17]) <= 0)
    m.Equation(-(1.5930000000000002*x[17]) <= 0)
    m.Minimize(5.804*x[20] - 10.905*x[0] - 12.443*x[1] - 11.622*x[2] - 11.258*x[3] - 11.258*x[4] - 5.818*x[14]
        - 6.638999999999999*x[15] - 3.5939999999999994*x[16] - 4.220000000000001*x[17]
        - 4.669999999999999*x[18] - 4.577999999999999*x[19] + 7.311*x[21] + 5.905*x[22] + 5.905*x[23]
        + 5.905*x[24] + 5.775*x[25] + 6.588*x[26] + 6.68*x[27] + 7.189*x[28] + 278.87)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
