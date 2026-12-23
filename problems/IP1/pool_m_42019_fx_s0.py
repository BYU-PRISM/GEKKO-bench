"""pool_m_42019_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  60 variables (0 integer), 42 equations, 30 slacks
Model:        30 variables, 42 constraints (12 equalities), 132 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -1621.38631158, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_m_42019_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=111.282))
    x.append(m.Var(0, lb=0, ub=23.692))
    x.append(m.Var(0, lb=0, ub=86.116))
    x.append(m.Var(0, lb=0, ub=27.692))
    x.append(m.Var(0, lb=0, ub=28.756))
    x.append(m.Var(0, lb=0, ub=28.618))
    x.append(m.Var(0, lb=0, ub=21.625))
    x.append(m.Var(2.7435, lb=0.516, ub=4.971))
    x.append(m.Var(2.9835000000000003, lb=1.179, ub=4.788))
    x.append(m.Var(2.343, lb=0.632, ub=4.054))
    x.append(m.Var(2.7435, lb=0.516, ub=4.971))
    x.append(m.Var(2.9835000000000003, lb=1.179, ub=4.788))
    x.append(m.Var(2.343, lb=0.632, ub=4.054))
    x.append(m.Var(2.7435, lb=0.516, ub=4.971))
    x.append(m.Var(2.9835000000000003, lb=1.179, ub=4.788))
    x.append(m.Var(2.343, lb=0.632, ub=4.054))
    x.append(m.Var(0, lb=0, ub=25.97))
    x.append(m.Var(0, lb=0, ub=28.701))
    x.append(m.Var(0, lb=0, ub=29.713))
    x.append(m.Var(0, lb=0, ub=19.952))
    x.append(m.Var(0, lb=0, ub=19.856))
    x.append(m.Var(0, lb=0, ub=22.882))
    x.append(m.Var(0, lb=0, ub=24.266))
    x.append(m.Var(0, lb=0, ub=23.861))
    x.append(m.Var(0, lb=0, ub=29.376))
    x.append(m.Var(0, lb=0, ub=43.347))
    x.append(m.Var(0, lb=0, ub=37.276))
    x.append(m.Var(0, lb=0, ub=42.487))
    x.append(m.Var(0, lb=0, ub=40.146))
    x.append(m.Var(0, lb=0, ub=23.78))
    m.Equation(2.651*x[24] + 0.516*x[26] + 2.502*x[28] - x[7]*(x[0] + x[1]) == 0)
    m.Equation(1.878*x[24] + 3.189*x[26] + 3.497*x[28] - x[8]*(x[0] + x[1]) == 0)
    m.Equation(4.054*x[24] + 1.948*x[26] + 2.356*x[28] - x[9]*(x[0] + x[1]) == 0)
    m.Equation(0.516*x[27] + 0.681*x[29] - x[10]*(x[2] + x[3]) == 0)
    m.Equation(3.189*x[27] + 3.901*x[29] - x[11]*(x[2] + x[3]) == 0)
    m.Equation(1.948*x[27] + 0.632*x[29] - x[12]*(x[2] + x[3]) == 0)
    m.Equation(2.651*x[25] - x[13]*(x[4] + x[5] + x[6]) == 0)
    m.Equation(1.878*x[25] - x[14]*(x[4] + x[5] + x[6]) == 0)
    m.Equation(4.054*x[25] - x[15]*(x[4] + x[5] + x[6]) == 0)
    m.Equation(2.164*x[23] - 2.807*x[4] - 0.7759999999999998*x[20] + x[13]*x[4] <= 0)
    m.Equation(0.5880000000000001*x[20] - 4.2*x[4] - 1.46*x[23] + x[14]*x[4] <= 0)
    m.Equation(0.3310000000000004*x[20] - 3.006*x[4] - 1.5899999999999999*x[23] + x[15]*x[4] <= 0)
    m.Equation(1.576*x[16] - 2.302*x[0] - 2.302*x[5] - 0.2709999999999999*x[21] + x[7]*x[0] + x[13]*x[5] <= 0)
    m.Equation(1.9140000000000001*x[21] - 2.874*x[0] - 2.874*x[5] - 1.695*x[16] + x[8]*x[0] + x[14]*x[5] <= 0)
    m.Equation(0.5490000000000004*x[21] - 2.788*x[0] - 2.788*x[5] - 1.4369999999999998*x[16] + x[9]*x[0] + x[15]*x[5] <= 0)
    m.Equation(2.427*x[17] - 1.451*x[2] + 0.5800000000000001*x[22] + x[10]*x[2] <= 0)
    m.Equation(1.1380000000000003*x[22] - 3.65*x[2] - 2.471*x[17] + x[11]*x[2] <= 0)
    m.Equation(1.4190000000000003*x[22] - 1.918*x[2] - 0.567*x[17] + x[12]*x[2] <= 0)
    m.Equation(1.1260000000000003*x[18] - 2.752*x[1] - 2.752*x[6] + x[7]*x[1] + x[13]*x[6] <= 0)
    m.Equation(x[8]*x[1] - 2.566*x[1] - 2.566*x[6] - 1.3869999999999998*x[18] + x[14]*x[6] <= 0)
    m.Equation(x[9]*x[1] - 2.824*x[1] - 2.824*x[6] - 1.4729999999999999*x[18] + x[15]*x[6] <= 0)
    m.Equation(1.475*x[19] - 2.403*x[3] + x[10]*x[3] <= 0)
    m.Equation(x[11]*x[3] - 2.959*x[3] - 1.78*x[19] <= 0)
    m.Equation(x[12]*x[3] - 2.095*x[3] - 0.7440000000000002*x[19] <= 0)
    m.Equation(x[16] + x[17] + x[18] + x[19] <= 64.362)
    m.Equation(x[24] + x[25] <= 71.734)
    m.Equation(x[26] + x[27] <= 64.645)
    m.Equation(x[20] + x[21] + x[22] <= 61.458)
    m.Equation(x[23] <= 10.001)
    m.Equation(x[28] <= 39.089)
    m.Equation(x[29] <= 24.8)
    m.Equation(x[4] + x[20] + x[23] <= 26.083)
    m.Equation(x[0] + x[5] + x[16] + x[21] <= 147.376)
    m.Equation(x[2] + x[17] + x[22] <= 80.169)
    m.Equation(x[1] + x[6] + x[18] <= 55.817)
    m.Equation(x[3] + x[19] <= 22.056)
    m.Equation(x[24] - x[0] - x[1] + x[26] + x[28] == 0)
    m.Equation(x[27] - x[2] - x[3] + x[29] == 0)
    m.Equation(x[25] - x[4] - x[5] - x[6] == 0)
    m.Equation(x[24] + x[26] + x[28] <= 117.993)
    m.Equation(x[27] + x[29] <= 57.545)
    m.Equation(x[25] <= 50.345)
    m.Minimize(5.775*x[24] - 11.929*x[0] - 11.821*x[1] - 13.024*x[2] - 12.736*x[3] - 10.096*x[4] - 11.929*x[5]
        - 11.821*x[6] - 5.248*x[16] - 6.342999999999999*x[17] - 5.14*x[18] - 6.055000000000001*x[19]
        - 4.861*x[20] - 6.694*x[21] - 7.788999999999999*x[22] - 4.226*x[23] + 5.775*x[25] + 7.233*x[26]
        + 7.233*x[27] + 6.015*x[28] + 7.558*x[29] + 276.599)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
