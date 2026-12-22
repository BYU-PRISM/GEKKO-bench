"""pool_s_41010

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  55 variables (12 integer), 33 equations, 27 slacks
Model:        28 variables, 33 constraints (6 equalities), 100 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -333.119073258, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41010.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=25.603))
    x.append(m.Var(0, lb=0, ub=18.198))
    x.append(m.Var(0, lb=0, ub=42.262))
    x.append(m.Var(0, lb=0, ub=20.905))
    x.append(m.Var(0, lb=0, ub=20.952))
    x.append(m.Var(0, lb=0, ub=32.596))
    x.append(m.Var(3.063, lb=1.338, ub=4.788))
    x.append(m.Var(2.6355, lb=0.773, ub=4.498))
    x.append(m.Var(3.063, lb=1.338, ub=4.788))
    x.append(m.Var(2.6355, lb=0.773, ub=4.498))
    x.append(m.Var(0, lb=0, ub=39.728))
    x.append(m.Var(0, lb=0, ub=30.445))
    x.append(m.Var(0, lb=0, ub=30.004))
    x.append(m.Var(0, lb=0, ub=20.429))
    x.append(m.Var(0, lb=0, ub=18.872))
    x.append(m.Var(0, lb=0, ub=23.583))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    m.Equation(2.406*x[10] + 1.338*x[11] - x[6]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(2.725*x[10] + 0.773*x[11] - x[7]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(1.338*x[12] + 2.877*x[13] - x[8]*(x[3] + x[4] + x[5]) == 0)
    m.Equation(0.773*x[12] + 4.498*x[13] - x[9]*(x[3] + x[4] + x[5]) == 0)
    m.Equation(0.2200000000000002*x[14] - 2.186*x[0] - 2.186*x[3] + x[6]*x[0] + x[8]*x[3] <= 0)
    m.Equation(0.30600000000000005*x[14] - 2.419*x[0] - 2.419*x[3] + x[7]*x[0] + x[9]*x[3] <= 0)
    m.Equation(x[6]*x[1] - 1.922*x[1] - 1.922*x[4] + x[8]*x[4] <= 0)
    m.Equation(x[7]*x[1] - 2.087*x[1] - 2.087*x[4] + x[9]*x[4] <= 0)
    m.Equation(2.8160000000000003*x[15] - 1.972*x[2] - 1.972*x[5] + x[6]*x[2] + x[8]*x[5] <= 0)
    m.Equation(0.7489999999999999*x[15] - 1.917*x[2] - 1.917*x[5] + x[7]*x[2] + x[9]*x[5] <= 0)
    m.Equation(x[10] - 39.728*x[16] <= 0)
    m.Equation(x[11] - 30.445*x[17] <= 0)
    m.Equation(x[12] - 30.004*x[18] <= 0)
    m.Equation(x[13] - 20.429*x[19] <= 0)
    m.Equation(x[0] - 25.603*x[20] <= 0)
    m.Equation(x[1] - 18.198*x[21] <= 0)
    m.Equation(x[2] - 42.262*x[22] <= 0)
    m.Equation(x[3] - 20.905*x[23] <= 0)
    m.Equation(x[4] - 20.952*x[24] <= 0)
    m.Equation(x[5] - 32.596*x[25] <= 0)
    m.Equation(x[14] - 18.872*x[26] <= 0)
    m.Equation(x[15] - 23.583*x[27] <= 0)
    m.Equation(x[10] + x[14] <= 26.546)
    m.Equation(x[15] <= 10.001)
    m.Equation(x[11] + x[12] <= 40.72)
    m.Equation(x[13] <= 12.847)
    m.Equation(x[0] + x[3] + x[14] <= 25.335)
    m.Equation(x[1] + x[4] <= 12.02)
    m.Equation(x[2] + x[5] + x[15] <= 53.515)
    m.Equation(x[10] - x[0] - x[1] - x[2] + x[11] == 0)
    m.Equation(x[12] - x[3] - x[4] - x[5] + x[13] == 0)
    m.Equation(x[10] + x[11] <= 28.305)
    m.Equation(x[12] + x[13] <= 43.823)
    m.Minimize(5.855*x[10] - 12.227*x[0] - 14.037*x[1] - 13.203*x[2] - 12.227*x[3] - 14.037*x[4] - 13.203*x[5]
        + 9.211*x[11] + 9.211*x[12] + 4.65*x[13] - 6.372*x[14] - 8.466999999999999*x[15] + 8.009*x[16]
        + 11.097*x[17] + 8.326*x[18] + 22.84*x[19] + 7.992*x[20] + 4.732*x[21] + 13.121*x[22]
        + 18.745*x[23] + 8.078*x[24] + 21.71*x[25] + 24.519*x[26] + 15.686*x[27])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
