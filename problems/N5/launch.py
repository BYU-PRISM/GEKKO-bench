"""launch

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  launch vehicle design
Type:         NLP, minimize
Solver size:  44 variables (0 integer), 28 equations, 6 slacks
Model:        38 variables, 28 constraints (22 equalities), 58 linear or quadratic nonzeros
Features:     convexity not established; quadratic constraints; nonlinear constraints; functions: log division
              powers
Reference:    2257.79733034, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       launch.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(2176, lb=50))
    x.append(m.Var(564, lb=50))
    x.append(m.Var(144, lb=50))
    x += [m.Var(1, lb=1) for _ in range(3)]
    x.append(m.Var(0.3, lb=0.25, ub=0.3))
    x.append(m.Var(0.29, lb=0.24, ub=0.29))
    x.append(m.Var(0.21, lb=0.16, ub=0.21))
    x += [m.Var(0) for _ in range(3)]
    x.append(m.Var(1.2, lb=1.2, ub=1.4))
    x.append(m.Var(0.6, lb=0.6, ub=0.75))
    x.append(m.Var(0.7, lb=0.7, ub=0.9))
    x.append(m.Var(155, lb=100))
    x.append(m.Var(314, lb=100))
    x.append(m.Var(403, lb=100))
    x += [m.Var(240, lb=240, ub=290) for _ in range(2)]
    x.append(m.Var(340, lb=340, ub=375))
    x += [m.Var(1, lb=1) for _ in range(3)]
    x.append(m.Var(136, lb=5))
    x.append(m.Var(47, lb=5))
    x.append(m.Var(16, lb=5))
    x.append(m.Var(2.5, lb=2.5, ub=4))
    x.append(m.Var(125, lb=125, ub=150))
    x.append(m.Var(75, lb=75, ub=100))
    x.append(m.Var(50, lb=50, ub=70))
    x.append(m.Var(746, lb=20))
    x.append(m.Var(96, lb=20))
    x.append(m.Var(129, lb=20))
    x += [m.Var(1000, lb=1000) for _ in range(3)]
    x.append(m.Var(38632, lb=35000, ub=50000))
    m.Equation(x[12]*x[9] - x[3] == 0)
    m.Equation(x[13]*x[10] - x[4] == 0)
    m.Equation(x[14]*x[11] - x[5] == 0)
    m.Equation((1 - x[6])*x[9] - x[0] == 0)
    m.Equation((1 - x[7])*x[10] - x[1] == 0)
    m.Equation((1 - x[8])*x[11] - x[2] == 0)
    m.Equation(x[18]*x[0] - x[3]*x[15] == 0)
    m.Equation(x[19]*x[1] - x[4]*x[16] == 0)
    m.Equation(x[20]*x[2] - x[5]*x[17] == 0)
    m.Equation(x[34] - 31.8*(x[18]*m.log(1/x[6])) == 0)
    m.Equation(x[35] - 31.8*(x[19]*m.log(1/x[7])) == 0)
    m.Equation(x[36] - 31.8*(x[20]*m.log(1/x[8])) == 0)
    m.Equation(0.5*x[24] - x[21] == 0)
    m.Equation(0.6*x[25] - x[22] == 0)
    m.Equation(0.7*x[26] - x[23] == 0)
    m.Equation(x[9] - x[0] - x[1] - x[2] - x[24] - x[25] - x[26] - x[27] == 20)
    m.Equation(x[10] - x[1] - x[2] - x[25] - x[26] - x[27] == 20)
    m.Equation(x[11] - x[2] - x[26] - x[27] == 20)
    m.Equation(x[3] - 5*x[31] == 0)
    m.Equation(x[4] - 5*x[32] == 0)
    m.Equation(x[5] - x[33] == 0)
    m.Equation(12*x[24] - x[0] <= 0)
    m.Equation(10*x[25] - x[1] <= 0)
    m.Equation(7*x[26] - x[2] <= 0)
    m.Equation(x[0] - 16*x[24] <= 0)
    m.Equation(x[1] - 12*x[25] <= 0)
    m.Equation(x[2] - 9*x[26] <= 0)
    m.Equation(x[37] - x[34] - x[35] - x[36] == 0)
    m.Minimize(0.007927717453312685*x[31] + 0.007927717453312685*x[32] + 0.0006000523169326759*x[33]
        + 5272.77*(x[21]**1.2781*x[24]**(-0.1959)*x[6]**2.4242*x[3]**0.38745*x[0]**(-0.9904))
        + 5272.77*(x[22]**1.2781*x[25]**(-0.1959)*x[7]**2.4242*x[4]**0.38745*x[1]**(-0.9904))
        + 5272.77*(x[23]**1.2781*x[26]**(-0.1959)*x[8]**2.4242*x[5]**0.38745*x[2]**(-0.9904))
        + 1.9082152567568191*(x[21]**0.3322*x[6]**(-1.5935)*x[0]**0.2362*x[28]**0.1079)
        + 1.9082152567568191*(x[22]**0.3322*x[7]**(-1.5935)*x[1]**0.2362*x[29]**0.1079)
        + 1.4712070966622297*(x[23]**0.3322*x[8]**(-1.5935)*x[2]**0.2362*x[30]**0.1079)
        + 160.99*(0.001*x[31])**(-0.146) + 282.874*(0.001*x[31])**0.648 + 160.99*(0.001*x[32])**(-0.146)
        + 282.874*(0.001*x[32])**0.648 + 181.806*(0.001*x[33])**0.539 + 232.57*(0.001*x[33])**0.772
        + 95.39876781947974*(0.001*x[31])**0.736 + 37.04924645807137*(0.001*x[31])**(-0.229)
        + 95.39876781947974*(0.001*x[32])**0.736 + 37.04924645807137*(0.001*x[32])**(-0.229)
        - 0.0071937965719016984*(0.001*x[33])**(-1.33) + 447.0728183625525*(0.001*x[33])**0.498
        + 0.1637577*(1000*x[27])**0.786 + 0.125678613298076*(1000*x[27])**0.786
        + 85*(0.003*x[0] + 0.003*x[1] + 0.003*x[2])**0.46 - 850.76)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
