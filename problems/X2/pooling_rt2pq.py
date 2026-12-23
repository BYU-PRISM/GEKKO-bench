"""pooling_rt2pq

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         NLP, minimize
Solver size:  66 variables (0 integer), 52 equations, 32 slacks
Model:        34 variables, 52 constraints (20 equalities), 263 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -4391.825893, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       pooling_rt2pq.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=12.5) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=17.5) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=60.98))
    x += [m.Var(0, lb=0, ub=161.29) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=5))
    x += [m.Var(0, lb=0, ub=12.5) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=17.5) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=12.5) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=17.5) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=5) for _ in range(6)]
    m.Equation(x[16] - x[0]*x[6] == 0)
    m.Equation(x[17] - x[0]*x[7] == 0)
    m.Equation(x[18] - x[0]*x[8] == 0)
    m.Equation(x[19] - x[1]*x[9] == 0)
    m.Equation(x[20] - x[1]*x[10] == 0)
    m.Equation(x[21] - x[1]*x[11] == 0)
    m.Equation(x[22] - x[2]*x[6] == 0)
    m.Equation(x[23] - x[2]*x[7] == 0)
    m.Equation(x[24] - x[2]*x[8] == 0)
    m.Equation(x[25] - x[3]*x[9] == 0)
    m.Equation(x[26] - x[3]*x[10] == 0)
    m.Equation(x[27] - x[3]*x[11] == 0)
    m.Equation(x[28] - x[4]*x[6] == 0)
    m.Equation(x[29] - x[4]*x[7] == 0)
    m.Equation(x[30] - x[4]*x[8] == 0)
    m.Equation(x[31] - x[5]*x[9] == 0)
    m.Equation(x[32] - x[5]*x[10] == 0)
    m.Equation(x[33] - x[5]*x[11] == 0)
    m.Equation(x[12] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] <= 60.98)
    m.Equation(x[13] + x[14] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] <= 161.29)
    m.Equation(x[15] + x[28] + x[29] + x[30] + x[31] + x[32] + x[33] <= 5)
    m.Equation(x[16] + x[17] + x[18] + x[22] + x[23] + x[24] + x[28] + x[29] + x[30] <= 12.5)
    m.Equation(x[19] + x[20] + x[21] + x[25] + x[26] + x[27] + x[31] + x[32] + x[33] <= 17.5)
    m.Equation(x[13] + x[15] + x[16] + x[19] + x[22] + x[25] + x[28] + x[31] >= 5)
    m.Equation(x[12] + x[17] + x[20] + x[23] + x[26] + x[29] + x[32] >= 5)
    m.Equation(x[14] + x[18] + x[21] + x[24] + x[27] + x[30] + x[33] >= 5)
    m.Equation(x[13] + x[15] + x[16] + x[19] + x[22] + x[25] + x[28] + x[31] <= 300)
    m.Equation(x[12] + x[17] + x[20] + x[23] + x[26] + x[29] + x[32] <= 300)
    m.Equation(x[14] + x[18] + x[21] + x[24] + x[27] + x[30] + x[33] <= 300)
    m.Equation(0.0299999999999999*x[16] - 0.17*x[13] - 0.04*x[15] + 0.0299999999999999*x[19] - 0.17*x[22] - 0.17*x[25]
        - 0.04*x[28] - 0.04*x[31] <= 0)
    m.Equation(-(3*x[13]) - 3*x[15] - 3*x[22] - 3*x[25] - 3*x[28] - 3*x[31] <= 0)
    m.Equation(-(26.1*x[13]) - 14.8*x[16] - 14.8*x[19] - 26.1*x[22] - 26.1*x[25] <= 0)
    m.Equation(-(15.2*x[13]) - 8.2*x[16] - 8.2*x[19] - 15.2*x[22] - 15.2*x[25] <= 0)
    m.Equation(0.12*x[13] - 0.01*x[15] - 0.08*x[16] - 0.08*x[19] + 0.12*x[22] + 0.12*x[25] - 0.01*x[28] - 0.01*x[31] <= 0)
    m.Equation(7.09999999999999*x[13] - 19*x[15] - 4.2*x[16] - 4.2*x[19] + 7.09999999999999*x[22]
        + 7.09999999999999*x[25] - 19*x[28] - 19*x[31] <= 0)
    m.Equation(1.5*x[13] - 13.7*x[15] - 5.5*x[16] - 5.5*x[19] + 1.5*x[22] + 1.5*x[25] - 13.7*x[28] - 13.7*x[31] <= 0)
    m.Equation(0.0299999999999999*x[12] + 0.0299999999999999*x[17] + 0.0299999999999999*x[20] - 0.17*x[23]
        - 0.17*x[26] - 0.04*x[29] - 0.04*x[32] <= 0)
    m.Equation(2.1*x[12] + 2.1*x[17] + 2.1*x[20] - 0.9*x[23] - 0.9*x[26] - 0.9*x[29] - 0.9*x[32] <= 0)
    m.Equation(-(14.8*x[12]) - 14.8*x[17] - 14.8*x[20] - 26.1*x[23] - 26.1*x[26] <= 0)
    m.Equation(-(8.2*x[12]) - 8.2*x[17] - 8.2*x[20] - 15.2*x[23] - 15.2*x[26] <= 0)
    m.Equation(0.12*x[23] - 0.08*x[12] - 0.08*x[17] - 0.08*x[20] + 0.12*x[26] - 0.01*x[29] - 0.01*x[32] <= 0)
    m.Equation(8.09999999999999*x[23] - 3.2*x[12] - 3.2*x[17] - 3.2*x[20] + 8.09999999999999*x[26] - 18*x[29]
        - 18*x[32] <= 0)
    m.Equation(4.5*x[23] - 2.5*x[12] - 2.5*x[17] - 2.5*x[20] + 4.5*x[26] - 10.7*x[29] - 10.7*x[32] <= 0)
    m.Equation(0.0299999999999999*x[18] - 0.17*x[14] + 0.0299999999999999*x[21] - 0.17*x[24] - 0.17*x[27] - 0.04*x[30]
        - 0.04*x[33] <= 0)
    m.Equation(-(3*x[14]) - 3*x[24] - 3*x[27] - 3*x[30] - 3*x[33] <= 0)
    m.Equation(-(26.1*x[14]) - 14.8*x[18] - 14.8*x[21] - 26.1*x[24] - 26.1*x[27] <= 0)
    m.Equation(-(15.2*x[14]) - 8.2*x[18] - 8.2*x[21] - 15.2*x[24] - 15.2*x[27] <= 0)
    m.Equation(0.12*x[14] - 0.08*x[18] - 0.08*x[21] + 0.12*x[24] + 0.12*x[27] - 0.01*x[30] - 0.01*x[33] <= 0)
    m.Equation(3.09999999999999*x[14] - 8.2*x[18] - 8.2*x[21] + 3.09999999999999*x[24] + 3.09999999999999*x[27]
        - 23*x[30] - 23*x[33] <= 0)
    m.Equation(-(7*x[18]) - 7*x[21] - 15.2*x[30] - 15.2*x[33] <= 0)
    m.Equation(x[0] + x[2] + x[4] == 1)
    m.Equation(x[1] + x[3] + x[5] == 1)
    m.Minimize(110*x[15] - 180.8*x[12] - 128*x[13] - 88*x[14] - 140.8*x[16] - 180.8*x[17] - 100.8*x[18] - 140.8*x[19]
        - 180.8*x[20] - 100.8*x[21] - 128*x[22] - 168*x[23] - 88*x[24] - 128*x[25] - 168*x[26] - 88*x[27]
        + 110*x[28] + 70*x[29] + 150*x[30] + 110*x[31] + 70*x[32] + 150*x[33])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
