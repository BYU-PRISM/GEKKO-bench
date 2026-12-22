"""batch_nc

Set:          X2, MINLPLib
Application:  Multi-Product Batch Plant Design
Type:         MINLP, minimize
Solver size:  95 variables (12 integer), 67 equations, 61 slacks
Model:        34 variables, 67 constraints (6 equalities), 78 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; nonlinear constraints; functions: division
              powers
Reference:    285506.5082, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       batch_nc.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=1, ub=4) for _ in range(6)]
    x.append(m.Var(86.4583333333333, lb=86.4583333333333, ub=379.746835443038))
    x.append(m.Var(42.5, lb=42.5, ub=882.352941176471))
    x.append(m.Var(89.25, lb=89.25, ub=833.333333333333))
    x.append(m.Var(23.3333333333333, lb=23.3333333333333, ub=638.297872340426))
    x.append(m.Var(21, lb=21, ub=666.666666666667))
    x.append(m.Var(2.075, lb=2.075, ub=8.3))
    x.append(m.Var(1.7, lb=1.7, ub=6.8))
    x.append(m.Var(2.975, lb=2.975, ub=11.9))
    x.append(m.Var(0.875, lb=0.875, ub=3.5))
    x.append(m.Var(1.05, lb=1.05, ub=4.2))
    x += [m.Var(300, lb=300, ub=3000) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    m.Equation(x[0]*x[11] >= 6.4)
    m.Equation(x[1]*x[11] >= 4.7)
    m.Equation(x[2]*x[11] >= 8.3)
    m.Equation(x[3]*x[11] >= 3.9)
    m.Equation(x[4]*x[11] >= 2.1)
    m.Equation(x[5]*x[11] >= 1.2)
    m.Equation(x[0]*x[12] >= 6.8)
    m.Equation(x[1]*x[12] >= 6.4)
    m.Equation(x[2]*x[12] >= 6.5)
    m.Equation(x[3]*x[12] >= 4.4)
    m.Equation(x[4]*x[12] >= 2.3)
    m.Equation(x[5]*x[12] >= 3.2)
    m.Equation(x[0]*x[13] >= 1)
    m.Equation(x[1]*x[13] >= 6.3)
    m.Equation(x[2]*x[13] >= 5.4)
    m.Equation(x[3]*x[13] >= 11.9)
    m.Equation(x[4]*x[13] >= 5.7)
    m.Equation(x[5]*x[13] >= 6.2)
    m.Equation(x[0]*x[14] >= 3.2)
    m.Equation(x[1]*x[14] >= 3)
    m.Equation(x[2]*x[14] >= 3.5)
    m.Equation(x[3]*x[14] >= 3.3)
    m.Equation(x[4]*x[14] >= 2.8)
    m.Equation(x[5]*x[14] >= 3.4)
    m.Equation(x[0]*x[15] >= 2.1)
    m.Equation(x[1]*x[15] >= 2.5)
    m.Equation(x[2]*x[15] >= 4.2)
    m.Equation(x[3]*x[15] >= 3.6)
    m.Equation(x[4]*x[15] >= 3.7)
    m.Equation(x[5]*x[15] >= 2.2)
    m.Equation(250000*x[11]/x[6] + 150000*x[12]/x[7] + 180000*x[13]/x[8] + 160000*x[14]/x[9] + 120000*x[15]/x[10] <= 6000)
    m.Equation(x[16] - 7.9*x[6] >= 0)
    m.Equation(x[17] - 2*x[6] >= 0)
    m.Equation(x[18] - 5.2*x[6] >= 0)
    m.Equation(x[19] - 4.9*x[6] >= 0)
    m.Equation(x[20] - 6.1*x[6] >= 0)
    m.Equation(x[21] - 4.2*x[6] >= 0)
    m.Equation(x[16] - 0.7*x[7] >= 0)
    m.Equation(x[17] - 0.8*x[7] >= 0)
    m.Equation(x[18] - 0.9*x[7] >= 0)
    m.Equation(x[19] - 3.4*x[7] >= 0)
    m.Equation(x[20] - 2.1*x[7] >= 0)
    m.Equation(x[21] - 2.5*x[7] >= 0)
    m.Equation(x[16] - 0.7*x[8] >= 0)
    m.Equation(x[17] - 2.6*x[8] >= 0)
    m.Equation(x[18] - 1.6*x[8] >= 0)
    m.Equation(x[19] - 3.6*x[8] >= 0)
    m.Equation(x[20] - 3.2*x[8] >= 0)
    m.Equation(x[21] - 2.9*x[8] >= 0)
    m.Equation(x[16] - 4.7*x[9] >= 0)
    m.Equation(x[17] - 2.3*x[9] >= 0)
    m.Equation(x[18] - 1.6*x[9] >= 0)
    m.Equation(x[19] - 2.7*x[9] >= 0)
    m.Equation(x[20] - 1.2*x[9] >= 0)
    m.Equation(x[21] - 2.5*x[9] >= 0)
    m.Equation(x[16] - 1.2*x[10] >= 0)
    m.Equation(x[17] - 3.6*x[10] >= 0)
    m.Equation(x[18] - 2.4*x[10] >= 0)
    m.Equation(x[19] - 4.5*x[10] >= 0)
    m.Equation(x[20] - 1.6*x[10] >= 0)
    m.Equation(x[21] - 2.1*x[10] >= 0)
    m.Equation(x[0] - x[22] - 2*x[28] == 1)
    m.Equation(x[1] - x[23] - 2*x[29] == 1)
    m.Equation(x[2] - x[24] - 2*x[30] == 1)
    m.Equation(x[3] - x[25] - 2*x[31] == 1)
    m.Equation(x[4] - x[26] - 2*x[32] == 1)
    m.Equation(x[5] - x[27] - 2*x[33] == 1)
    m.Minimize(250*(x[16]**0.6*x[0]) + 250*(x[17]**0.6*x[1]) + 250*(x[18]**0.6*x[2]) + 250*(x[19]**0.6*x[3])
        + 250*(x[20]**0.6*x[4]) + 250*(x[21]**0.6*x[5]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
