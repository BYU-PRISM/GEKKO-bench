"""pooling_rt2tp

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         NLP, minimize
Solver size:  66 variables (0 integer), 52 equations, 32 slacks
Model:        34 variables, 52 constraints (20 equalities), 263 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -4391.825893, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       pooling_rt2tp.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=12.5))
    x.append(m.Var(0, lb=0, ub=17.5))
    x.append(m.Var(0, lb=0, ub=12.5))
    x.append(m.Var(0, lb=0, ub=17.5))
    x += [m.Var(0, lb=0, ub=5) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=12.5) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=17.5) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=12.5) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=17.5) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=5) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=60.98))
    x += [m.Var(0, lb=0, ub=161.29) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=5))
    m.Equation(x[12] - x[0]*x[6] == 0)
    m.Equation(x[13] - x[1]*x[6] == 0)
    m.Equation(x[14] - x[2]*x[6] == 0)
    m.Equation(x[15] - x[3]*x[7] == 0)
    m.Equation(x[16] - x[4]*x[7] == 0)
    m.Equation(x[17] - x[5]*x[7] == 0)
    m.Equation(x[18] - x[0]*x[8] == 0)
    m.Equation(x[19] - x[1]*x[8] == 0)
    m.Equation(x[20] - x[2]*x[8] == 0)
    m.Equation(x[21] - x[3]*x[9] == 0)
    m.Equation(x[22] - x[4]*x[9] == 0)
    m.Equation(x[23] - x[5]*x[9] == 0)
    m.Equation(x[24] - x[0]*x[10] == 0)
    m.Equation(x[25] - x[1]*x[10] == 0)
    m.Equation(x[26] - x[2]*x[10] == 0)
    m.Equation(x[27] - x[3]*x[11] == 0)
    m.Equation(x[28] - x[4]*x[11] == 0)
    m.Equation(x[29] - x[5]*x[11] == 0)
    m.Equation(x[12] + x[13] + x[14] + x[15] + x[16] + x[17] + x[30] <= 60.98)
    m.Equation(x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[31] + x[32] <= 161.29)
    m.Equation(x[24] + x[25] + x[26] + x[27] + x[28] + x[29] + x[33] <= 5)
    m.Equation(x[12] + x[13] + x[14] + x[18] + x[19] + x[20] + x[24] + x[25] + x[26] <= 12.5)
    m.Equation(x[15] + x[16] + x[17] + x[21] + x[22] + x[23] + x[27] + x[28] + x[29] <= 17.5)
    m.Equation(x[12] + x[15] + x[18] + x[21] + x[24] + x[27] + x[31] + x[33] >= 5)
    m.Equation(x[13] + x[16] + x[19] + x[22] + x[25] + x[28] + x[30] >= 5)
    m.Equation(x[14] + x[17] + x[20] + x[23] + x[26] + x[29] + x[32] >= 5)
    m.Equation(x[12] + x[15] + x[18] + x[21] + x[24] + x[27] + x[31] + x[33] <= 300)
    m.Equation(x[13] + x[16] + x[19] + x[22] + x[25] + x[28] + x[30] <= 300)
    m.Equation(x[14] + x[17] + x[20] + x[23] + x[26] + x[29] + x[32] <= 300)
    m.Equation(0.0299999999999999*x[12] + 0.0299999999999999*x[15] - 0.17*x[18] - 0.17*x[21] - 0.04*x[24] - 0.04*x[27]
        - 0.17*x[31] - 0.04*x[33] <= 0)
    m.Equation(-(3*x[18]) - 3*x[21] - 3*x[24] - 3*x[27] - 3*x[31] - 3*x[33] <= 0)
    m.Equation(-(14.8*x[12]) - 14.8*x[15] - 26.1*x[18] - 26.1*x[21] - 26.1*x[31] <= 0)
    m.Equation(-(8.2*x[12]) - 8.2*x[15] - 15.2*x[18] - 15.2*x[21] - 15.2*x[31] <= 0)
    m.Equation(0.12*x[18] - 0.08*x[12] - 0.08*x[15] + 0.12*x[21] - 0.01*x[24] - 0.01*x[27] + 0.12*x[31] - 0.01*x[33] <= 0)
    m.Equation(7.09999999999999*x[18] - 4.2*x[12] - 4.2*x[15] + 7.09999999999999*x[21] - 19*x[24] - 19*x[27]
        + 7.09999999999999*x[31] - 19*x[33] <= 0)
    m.Equation(1.5*x[18] - 5.5*x[12] - 5.5*x[15] + 1.5*x[21] - 13.7*x[24] - 13.7*x[27] + 1.5*x[31] - 13.7*x[33] <= 0)
    m.Equation(0.0299999999999999*x[13] + 0.0299999999999999*x[16] - 0.17*x[19] - 0.17*x[22] - 0.04*x[25] - 0.04*x[28]
        + 0.0299999999999999*x[30] <= 0)
    m.Equation(2.1*x[13] + 2.1*x[16] - 0.9*x[19] - 0.9*x[22] - 0.9*x[25] - 0.9*x[28] + 2.1*x[30] <= 0)
    m.Equation(-(14.8*x[13]) - 14.8*x[16] - 26.1*x[19] - 26.1*x[22] - 14.8*x[30] <= 0)
    m.Equation(-(8.2*x[13]) - 8.2*x[16] - 15.2*x[19] - 15.2*x[22] - 8.2*x[30] <= 0)
    m.Equation(0.12*x[19] - 0.08*x[13] - 0.08*x[16] + 0.12*x[22] - 0.01*x[25] - 0.01*x[28] - 0.08*x[30] <= 0)
    m.Equation(8.09999999999999*x[19] - 3.2*x[13] - 3.2*x[16] + 8.09999999999999*x[22] - 18*x[25] - 18*x[28]
        - 3.2*x[30] <= 0)
    m.Equation(4.5*x[19] - 2.5*x[13] - 2.5*x[16] + 4.5*x[22] - 10.7*x[25] - 10.7*x[28] - 2.5*x[30] <= 0)
    m.Equation(0.0299999999999999*x[14] + 0.0299999999999999*x[17] - 0.17*x[20] - 0.17*x[23] - 0.04*x[26] - 0.04*x[29]
        - 0.17*x[32] <= 0)
    m.Equation(-(3*x[20]) - 3*x[23] - 3*x[26] - 3*x[29] - 3*x[32] <= 0)
    m.Equation(-(14.8*x[14]) - 14.8*x[17] - 26.1*x[20] - 26.1*x[23] - 26.1*x[32] <= 0)
    m.Equation(-(8.2*x[14]) - 8.2*x[17] - 15.2*x[20] - 15.2*x[23] - 15.2*x[32] <= 0)
    m.Equation(0.12*x[20] - 0.08*x[14] - 0.08*x[17] + 0.12*x[23] - 0.01*x[26] - 0.01*x[29] + 0.12*x[32] <= 0)
    m.Equation(3.09999999999999*x[20] - 8.2*x[14] - 8.2*x[17] + 3.09999999999999*x[23] - 23*x[26] - 23*x[29]
        + 3.09999999999999*x[32] <= 0)
    m.Equation(-(7*x[14]) - 7*x[17] - 15.2*x[26] - 15.2*x[29] <= 0)
    m.Equation(x[0] + x[1] + x[2] == 1)
    m.Equation(x[3] + x[4] + x[5] == 1)
    m.Minimize(110*x[24] - 140.8*x[12] - 180.8*x[13] - 100.8*x[14] - 140.8*x[15] - 180.8*x[16] - 100.8*x[17]
        - 128*x[18] - 168*x[19] - 88*x[20] - 128*x[21] - 168*x[22] - 88*x[23] + 70*x[25] + 150*x[26]
        + 110*x[27] + 70*x[28] + 150*x[29] - 180.8*x[30] - 128*x[31] - 88*x[32] + 110*x[33])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
