"""st_e32

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  35 variables (18 integer), 18 equations, 1 slack
Model:        34 variables, 18 constraints (17 equalities), 105 linear or quadratic nonzeros
Features:     nonconvex; mixed integer; quadratic constraints; nonlinear constraints; functions: exp log
              division powers; fixed variables
Reference:    -1.430407283, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_e32.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=1, ub=1000) for _ in range(2)]
    x += [m.Var(1, lb=1, ub=100) for _ in range(2)]
    x += [m.Var(0.001, lb=0.001, ub=1) for _ in range(5)]
    x += [m.Var(0.001, lb=0.001, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=-10, ub=10))
    x += [m.Var(0, lb=0, ub=14, integer=integer) for _ in range(13)]
    x.append(m.Param(0))
    x += [m.Var(0, lb=0, ub=14, integer=integer) for _ in range(5)]
    x.append(m.Var(1, lb=1, ub=32.2))
    x.append(m.Var(18.4, lb=18.4, ub=100))
    x += [m.Var(1.4, lb=1.4, ub=14) for _ in range(2)]
    m.Equation(x[1]
        - x[0]/(0.0136065*x[12]
        - (0.0141*x[12] + 0.0189*x[13] + 0.0164*x[14] + 0.0067*x[15] + 0.0111*x[16] + 0.0105*x[17] + 0.0133*x[18]
        + 0.0068*x[19] + 0.0741*x[20] + 0.0204*x[21] + 0.0168*x[22] + 0.0098*x[23] + 0.0243*x[24]
        + 0.0295*x[25] + 0.013*x[26] + 0.0169*x[27] + 0.0031*x[28] + 0.0119*x[29] + 0.0019*x[30])**2
        + 0.0182385*x[13] + 0.015826*x[14] + 0.0064655*x[15] + 0.0107115*x[16] + 0.0101325*x[17]
        + 0.0128345*x[18] + 0.006562*x[19] + 0.0715065*x[20] + 0.02316*x[21] + 0.016212*x[22]
        + 0.009457*x[23] + 0.0234495*x[24] + 0.0284675*x[25] + 0.012545*x[26] + 0.0163085*x[27]
        + 0.0029915*x[28] + 0.0114835*x[29] + 0.0018335*x[30] + 0.584) == 0)
    m.Equation(x[2]
        - 1/(0.014*x[12] + 0.0096*x[13] + 0.0044*x[14] - 0.0011*x[15] + 0.0089*x[16] + 0.0081*x[17] - 0.0025*x[18]
        + 0.0066*x[19] - 0.0048*x[20] - 0.012*x[21] + 0.0017*x[22] - 0.0016*x[23] - 0.0013*x[24]
        - 0.0013*x[25] - 0.005*x[26] - 0.0042*x[27] - 0.002*x[28] - 0.0017*x[29] - 0.0019*x[30] + 0.113)**2 == 0)
    m.Equation(x[8] - x[0]/x[1] == 0)
    m.Equation(x[6] - 272.04/x[1] == 0)
    m.Equation(x[7] - 316.48/x[1] == 0)
    m.Equation(x[9] - m.log(x[2])*x[8]/(1 - x[8]) == 0)
    m.Equation(x[11] - (x[9] - (x[8] + 1)*x[10])/(x[8] + 3)/(1 - x[8])**2/x[10] == 0)
    m.Equation(x[4] - m.exp(-((x[11]*(x[6] + 3)*(1 - x[6])**3 - x[6]**2 + 1)*x[10]/x[6])) == 0)
    m.Equation(x[5] - m.exp(-((x[11]*(x[7] + 3)*(1 - x[7])**3 - x[7]**2 + 1)*x[10]/x[7])) == 0)
    m.Equation(x[33] - x[4]*x[2] == 0)
    m.Equation(x[34] - x[5]*x[2] == 0)
    m.Equation(x[32] - ((1 - x[6])/(1 - x[8]))**0.38*x[3] == 0)
    m.Equation(23.58*x[12] - x[0] + 22.88*x[13] + 21.74*x[14] + 18.25*x[15] - 0.03*x[16] + 38.13*x[17] + 66.86*x[18]
        + 93.84*x[19] + 92.88*x[20] + 76.34*x[21] + 22.42*x[22] + 31.22*x[23] + 73.23*x[24] + 50.17*x[25]
        + 52.82*x[26] + 11.74*x[27] + 63.56*x[28] + 68.78*x[29] + 52.1*x[30] == -198.2)
    m.Equation(8.8*x[12] + 7.26*x[13] + 5*x[14] + 1.76*x[15] + 4*x[16] + 8.6*x[17] + 9*x[18] + 8.6*x[19] + 10.7*x[20]
        + 10.7*x[21] + 8.4*x[22] + 8.4*x[23] + 14*x[24] + 10.5*x[25] + 10.5*x[26] + 7.5*x[27] + 10.7*x[28]
        + 8*x[29] + 8*x[30] - x[31] == 0)
    m.Equation(2.373*x[12] - x[3] + 2.226*x[13] + 1.691*x[14] + 0.636*x[15] - 0.67*x[16] + 4.532*x[17] + 6.582*x[18]
        + 9.52*x[19] + 16.826*x[20] + 12.499*x[21] + 2.41*x[22] + 4.682*x[23] + 10.788*x[24] + 6.436*x[25]
        + 6.93*x[26] + 1.896*x[27] + 6.884*x[28] + 6.817*x[29] + 5.984*x[30] == -15.3)
    m.Equation(x[10] - 0.4605*x[9] == 0.4835)
    m.Equation(x[12] - x[14] - 2*x[15] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[24] - x[27] + x[28] == 2)
    m.Equation(x[12] + x[13] + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24]
        + x[25] + x[26] + x[27] + x[28] + x[29] + x[30] >= 2)
    m.Minimize(-(x[32]/x[31]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
