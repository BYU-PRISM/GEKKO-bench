"""launch

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  The objective function to be minimized represents the total cost of the development and
              launching of a 3 stages space launching vehicle
Type:         NLP, minimize
Solver size:  45 variables (0 integer), 29 equations, 19 slacks
Model:        25 variables, 29 constraints (10 equalities), 89 linear or quadratic nonzeros
Features:     infeasible; convexity not established; quadratic constraints; nonlinear constraints; functions:
              log division powers; two-sided rows; wide coefficient range (1e+14)
Reference:    infeasible (SCIP on the source file)
Checked:      model equals the source; infeasible, as the source
Source:       launch.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(68, lb=1e-08, ub=10000))
    x.append(m.Var(136, lb=1e-08, ub=10000))
    x.append(m.Var(0.29988744, lb=0.25, ub=0.3))
    x.append(m.Var(3733, lb=1e-08, ub=10000))
    x.append(m.Var(2177, lb=1e-08, ub=10000))
    x.append(m.Var(746.6, lb=1e-08, ub=10000))
    x.append(m.Var(125, lb=125, ub=150))
    x.append(m.Var(28.2, lb=1e-08, ub=10000))
    x.append(m.Var(47, lb=1e-08, ub=10000))
    x.append(m.Var(0.28939109, lb=0.24, ub=0.29))
    x.append(m.Var(480, lb=1e-08, ub=10000))
    x.append(m.Var(566, lb=1e-08, ub=10000))
    x.append(m.Var(96, lb=1e-08, ub=10000))
    x.append(m.Var(75, lb=75, ub=100))
    x.append(m.Var(11.2, lb=1e-08, ub=10000))
    x.append(m.Var(16, lb=1e-08, ub=10000))
    x.append(m.Var(0.20980926, lb=0.16, ub=0.21))
    x.append(m.Var(129, lb=1e-08, ub=10000))
    x.append(m.Var(145, lb=1e-08, ub=10000))
    x.append(m.Var(129, lb=1e-08, ub=10000))
    x.append(m.Var(50, lb=50, ub=70))
    x.append(m.Var(2.5, lb=2.5, ub=4))
    x.append(m.Var(155, lb=1e-08, ub=10000))
    x.append(m.Var(314, lb=1e-08, ub=10000))
    x.append(m.Var(403, lb=1e-08, ub=10000))
    m.Equation(2.2424514000000003e-09*(x[19]/100)**(-1.33) - 2.5870000000000006e-12*x[5]
        - 2.5870000000000006e-12*x[12] - 1.9580000000000002e-11*x[19] - 4.7040096e-07*x[21]
        - 5.272770000000001e-05*(x[0]**1.2781*x[1]**(-0.1959)*x[2]**2.4242*x[3]**0.38745*x[4]**0.9904)
        - 1.60909e-06*(x[5]/1000)**(-0.146) - 2.8287400000000004e-06*(x[5]/1000)**0.648
        - 6.457084600000001e-09*(x[0]**0.3322*x[2]**(-1.5935)*x[4]**0.2363*x[6]**0.1079)
        - 3.1136196e-07*(x[5]/1000)**0.736 - 1.2092112e-07*(x[5]/1000)**(-0.229)
        - 3.1136196e-07*(x[12]/1000)**0.736 - 1.2092112e-07*(x[12]/1000)**(-0.229)
        - 5.272770000000001e-05*(x[7]**1.2781*x[8]**(-0.1959)*x[9]**2.4242*x[10]**0.38745*x[11]**0.9904)
        - 1.60909e-06*(x[12]/1000)**(-0.146) - 2.8287400000000004e-06*(x[12]/1000)**0.648
        - 6.457084600000001e-09*(x[7]**0.3322*x[9]**(-1.5935)*x[11]**0.2363*x[13]**0.1079)
        - 5.272770000000001e-05*(x[14]**1.2781*x[15]**(-0.1959)*x[16]**2.4242*x[17]**0.38745*x[18]**0.9904)
        - 1.8180600000000002e-06*(x[19]/1000)**0.539 - 2.3257e-06*(x[19]/1000)**0.772
        - 4.9783215e-09*(x[14]**0.3322*x[16]**(-1.5935)*x[18]**0.2363*x[20]**0.1079)
        - 2.0708238000000003e-07*(x[19]/100)**0.498
        - 2.55000001785e-08*(0.003*x[4] + 0.003*x[11] + 0.003*x[18])**0.46 <= -5.640169999999999e-06)
    m.Equation(20*x[2] - x[1] - x[8] - x[11] - x[15] - x[18] - x[21] + x[2]*x[21] == 20)
    m.Equation(20*x[9] - x[8] - x[15] - x[18] - x[21] + x[9]*x[21] == 20)
    m.Equation(20*x[16] - x[15] - x[21] + x[16]*x[21] == 20)
    m.Equation(240*x[4] - x[3]*x[22] <= 0)
    m.Equation(290*x[4] - x[3]*x[22] >= 0)
    m.Equation(240*x[11] - x[10]*x[23] <= 0)
    m.Equation(290*x[11] - x[10]*x[23] >= 0)
    m.Equation(340*x[18] - x[17]*x[24] <= 0)
    m.Equation(375*x[18] - x[17]*x[24] >= 0)
    r0 = m.Var(35000, lb=35000, ub=50000)
    m.Equation(r0 == (-(32*(x[3]*x[22]*m.log(x[2]))))/x[4] - 32*(x[10]*x[23]*m.log(x[9]))/x[11]
        - 32*(x[17]*x[24]*m.log(x[16]))/x[18])
    m.Equation(2*x[0] - x[1] == 0)
    m.Equation(0.6*x[8] - x[7] == 0)
    m.Equation(0.7*x[15] - x[14] == 0)
    m.Equation(5*x[5] - x[3] == 0)
    m.Equation(5*x[12] - x[10] == 0)
    m.Equation(x[17] - x[19] == 0)
    m.Equation(12*x[1] - x[4] <= 0)
    m.Equation(17*x[1] - x[4] >= 0)
    m.Equation(10*x[8] - x[11] <= 0)
    m.Equation(13*x[8] - x[11] >= 0)
    m.Equation(7*x[15] - x[18] <= 0)
    m.Equation(10*x[15] - x[18] >= 0)
    m.Equation(1.2*x[1] - x[3] + 1.2*x[4] + 1.2*x[8] + 1.2*x[11] + 1.2*x[15] + 1.2*x[18] + 1.2*x[21] <= -24)
    m.Equation(1.4*x[1] - x[3] + 1.4*x[4] + 1.4*x[8] + 1.4*x[11] + 1.4*x[15] + 1.4*x[18] + 1.4*x[21] >= -28)
    m.Equation(0.6*x[8] - x[10] + 0.6*x[11] + 0.6*x[15] + 0.6*x[18] + 0.6*x[21] <= -12)
    m.Equation(0.75*x[8] - x[10] + 0.75*x[11] + 0.75*x[15] + 0.75*x[18] + 0.75*x[21] >= -15)
    m.Equation(0.7*x[15] - x[17] + 0.7*x[18] + 0.7*x[21] <= -14)
    m.Equation(0.9*x[15] - x[17] + 0.9*x[18] + 0.9*x[21] >= -18)
    m.Minimize(2.5870000000000006e-12*x[5] + 2.5870000000000006e-12*x[12] + 1.9580000000000002e-11*x[19]
        + 4.7040096e-07*x[21]
        + 5.272770000000001e-05*(x[0]**1.2781*x[1]**(-0.1959)*x[2]**2.4242*x[3]**0.38745*x[4]**0.9904)
        + 1.60909e-06*(x[5]/1000)**(-0.146) + 2.8287400000000004e-06*(x[5]/1000)**0.648
        + 6.457084600000001e-09*(x[0]**0.3322*x[2]**(-1.5935)*x[4]**0.2363*x[6]**0.1079)
        + 3.1136196e-07*(x[5]/1000)**0.736 + 1.2092112e-07*(x[5]/1000)**(-0.229)
        + 3.1136196e-07*(x[12]/1000)**0.736 + 1.2092112e-07*(x[12]/1000)**(-0.229)
        + 5.272770000000001e-05*(x[7]**1.2781*x[8]**(-0.1959)*x[9]**2.4242*x[10]**0.38745*x[11]**0.9904)
        + 1.60909e-06*(x[12]/1000)**(-0.146) + 2.8287400000000004e-06*(x[12]/1000)**0.648
        + 6.457084600000001e-09*(x[7]**0.3322*x[9]**(-1.5935)*x[11]**0.2363*x[13]**0.1079)
        + 5.272770000000001e-05*(x[14]**1.2781*x[15]**(-0.1959)*x[16]**2.4242*x[17]**0.38745*x[18]**0.9904)
        + 1.8180600000000002e-06*(x[19]/1000)**0.539 + 2.3257e-06*(x[19]/1000)**0.772
        + 4.9783215e-09*(x[14]**0.3322*x[16]**(-1.5935)*x[18]**0.2363*x[20]**0.1079)
        - 2.2424514000000003e-09*(x[19]/100)**(-1.33) + 2.0708238000000003e-07*(x[19]/100)**0.498
        + 2.55000001785e-08*(0.003*x[4] + 0.003*x[11] + 0.003*x[18])**0.46 - 5.640169999999999e-06)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
