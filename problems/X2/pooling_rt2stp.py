"""pooling_rt2stp

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         NLP, minimize
Solver size:  78 variables (0 integer), 72 equations, 32 slacks
Model:        46 variables, 72 constraints (40 equalities), 287 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -4391.825893, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       pooling_rt2stp.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=12.5))
    x.append(m.Var(0, lb=0, ub=17.5))
    x.append(m.Var(0, lb=0, ub=12.5))
    x.append(m.Var(0, lb=0, ub=17.5))
    x += [m.Var(0, lb=0, ub=5) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=12.5) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=17.5) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=1) for _ in range(12)]
    x.append(m.Var(0, lb=0, ub=60.98))
    x += [m.Var(0, lb=0, ub=161.29) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=5))
    x += [m.Var(0, lb=0, ub=12.5) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=17.5) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=12.5) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=17.5) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=5) for _ in range(6)]
    m.Equation(x[28] - x[12]*x[6] == 0)
    m.Equation(x[29] - x[12]*x[7] == 0)
    m.Equation(x[30] - x[12]*x[8] == 0)
    m.Equation(x[31] - x[13]*x[9] == 0)
    m.Equation(x[32] - x[13]*x[10] == 0)
    m.Equation(x[33] - x[13]*x[11] == 0)
    m.Equation(x[34] - x[14]*x[6] == 0)
    m.Equation(x[35] - x[14]*x[7] == 0)
    m.Equation(x[36] - x[14]*x[8] == 0)
    m.Equation(x[37] - x[15]*x[9] == 0)
    m.Equation(x[38] - x[15]*x[10] == 0)
    m.Equation(x[39] - x[15]*x[11] == 0)
    m.Equation(x[40] - x[16]*x[6] == 0)
    m.Equation(x[41] - x[16]*x[7] == 0)
    m.Equation(x[42] - x[16]*x[8] == 0)
    m.Equation(x[43] - x[17]*x[9] == 0)
    m.Equation(x[44] - x[17]*x[10] == 0)
    m.Equation(x[45] - x[17]*x[11] == 0)
    m.Equation(x[28] - x[18]*x[0] == 0)
    m.Equation(x[29] - x[19]*x[0] == 0)
    m.Equation(x[30] - x[20]*x[0] == 0)
    m.Equation(x[31] - x[21]*x[1] == 0)
    m.Equation(x[32] - x[22]*x[1] == 0)
    m.Equation(x[33] - x[23]*x[1] == 0)
    m.Equation(x[34] - x[18]*x[2] == 0)
    m.Equation(x[35] - x[19]*x[2] == 0)
    m.Equation(x[36] - x[20]*x[2] == 0)
    m.Equation(x[37] - x[21]*x[3] == 0)
    m.Equation(x[38] - x[22]*x[3] == 0)
    m.Equation(x[39] - x[23]*x[3] == 0)
    m.Equation(x[40] - x[18]*x[4] == 0)
    m.Equation(x[41] - x[19]*x[4] == 0)
    m.Equation(x[42] - x[20]*x[4] == 0)
    m.Equation(x[43] - x[21]*x[5] == 0)
    m.Equation(x[44] - x[22]*x[5] == 0)
    m.Equation(x[45] - x[23]*x[5] == 0)
    m.Equation(x[24] + x[28] + x[29] + x[30] + x[31] + x[32] + x[33] <= 60.98)
    m.Equation(x[25] + x[26] + x[34] + x[35] + x[36] + x[37] + x[38] + x[39] <= 161.29)
    m.Equation(x[27] + x[40] + x[41] + x[42] + x[43] + x[44] + x[45] <= 5)
    m.Equation(x[28] + x[29] + x[30] + x[34] + x[35] + x[36] + x[40] + x[41] + x[42] <= 12.5)
    m.Equation(x[31] + x[32] + x[33] + x[37] + x[38] + x[39] + x[43] + x[44] + x[45] <= 17.5)
    m.Equation(x[25] + x[27] + x[28] + x[31] + x[34] + x[37] + x[40] + x[43] >= 5)
    m.Equation(x[24] + x[29] + x[32] + x[35] + x[38] + x[41] + x[44] >= 5)
    m.Equation(x[26] + x[30] + x[33] + x[36] + x[39] + x[42] + x[45] >= 5)
    m.Equation(x[25] + x[27] + x[28] + x[31] + x[34] + x[37] + x[40] + x[43] <= 300)
    m.Equation(x[24] + x[29] + x[32] + x[35] + x[38] + x[41] + x[44] <= 300)
    m.Equation(x[26] + x[30] + x[33] + x[36] + x[39] + x[42] + x[45] <= 300)
    m.Equation(0.0299999999999999*x[28] - 0.17*x[25] - 0.04*x[27] + 0.0299999999999999*x[31] - 0.17*x[34] - 0.17*x[37]
        - 0.04*x[40] - 0.04*x[43] <= 0)
    m.Equation(-(3*x[25]) - 3*x[27] - 3*x[34] - 3*x[37] - 3*x[40] - 3*x[43] <= 0)
    m.Equation(-(26.1*x[25]) - 14.8*x[28] - 14.8*x[31] - 26.1*x[34] - 26.1*x[37] <= 0)
    m.Equation(-(15.2*x[25]) - 8.2*x[28] - 8.2*x[31] - 15.2*x[34] - 15.2*x[37] <= 0)
    m.Equation(0.12*x[25] - 0.01*x[27] - 0.08*x[28] - 0.08*x[31] + 0.12*x[34] + 0.12*x[37] - 0.01*x[40] - 0.01*x[43] <= 0)
    m.Equation(7.09999999999999*x[25] - 19*x[27] - 4.2*x[28] - 4.2*x[31] + 7.09999999999999*x[34]
        + 7.09999999999999*x[37] - 19*x[40] - 19*x[43] <= 0)
    m.Equation(1.5*x[25] - 13.7*x[27] - 5.5*x[28] - 5.5*x[31] + 1.5*x[34] + 1.5*x[37] - 13.7*x[40] - 13.7*x[43] <= 0)
    m.Equation(0.0299999999999999*x[24] + 0.0299999999999999*x[29] + 0.0299999999999999*x[32] - 0.17*x[35]
        - 0.17*x[38] - 0.04*x[41] - 0.04*x[44] <= 0)
    m.Equation(2.1*x[24] + 2.1*x[29] + 2.1*x[32] - 0.9*x[35] - 0.9*x[38] - 0.9*x[41] - 0.9*x[44] <= 0)
    m.Equation(-(14.8*x[24]) - 14.8*x[29] - 14.8*x[32] - 26.1*x[35] - 26.1*x[38] <= 0)
    m.Equation(-(8.2*x[24]) - 8.2*x[29] - 8.2*x[32] - 15.2*x[35] - 15.2*x[38] <= 0)
    m.Equation(0.12*x[35] - 0.08*x[24] - 0.08*x[29] - 0.08*x[32] + 0.12*x[38] - 0.01*x[41] - 0.01*x[44] <= 0)
    m.Equation(8.09999999999999*x[35] - 3.2*x[24] - 3.2*x[29] - 3.2*x[32] + 8.09999999999999*x[38] - 18*x[41]
        - 18*x[44] <= 0)
    m.Equation(4.5*x[35] - 2.5*x[24] - 2.5*x[29] - 2.5*x[32] + 4.5*x[38] - 10.7*x[41] - 10.7*x[44] <= 0)
    m.Equation(0.0299999999999999*x[30] - 0.17*x[26] + 0.0299999999999999*x[33] - 0.17*x[36] - 0.17*x[39] - 0.04*x[42]
        - 0.04*x[45] <= 0)
    m.Equation(-(3*x[26]) - 3*x[36] - 3*x[39] - 3*x[42] - 3*x[45] <= 0)
    m.Equation(-(26.1*x[26]) - 14.8*x[30] - 14.8*x[33] - 26.1*x[36] - 26.1*x[39] <= 0)
    m.Equation(-(15.2*x[26]) - 8.2*x[30] - 8.2*x[33] - 15.2*x[36] - 15.2*x[39] <= 0)
    m.Equation(0.12*x[26] - 0.08*x[30] - 0.08*x[33] + 0.12*x[36] + 0.12*x[39] - 0.01*x[42] - 0.01*x[45] <= 0)
    m.Equation(3.09999999999999*x[26] - 8.2*x[30] - 8.2*x[33] + 3.09999999999999*x[36] + 3.09999999999999*x[39]
        - 23*x[42] - 23*x[45] <= 0)
    m.Equation(-(7*x[30]) - 7*x[33] - 15.2*x[42] - 15.2*x[45] <= 0)
    m.Equation(x[12] + x[14] + x[16] == 1)
    m.Equation(x[13] + x[15] + x[17] == 1)
    m.Equation(x[18] + x[19] + x[20] == 1)
    m.Equation(x[21] + x[22] + x[23] == 1)
    m.Minimize(110*x[27] - 180.8*x[24] - 128*x[25] - 88*x[26] - 140.8*x[28] - 180.8*x[29] - 100.8*x[30] - 140.8*x[31]
        - 180.8*x[32] - 100.8*x[33] - 128*x[34] - 168*x[35] - 88*x[36] - 128*x[37] - 168*x[38] - 88*x[39]
        + 110*x[40] + 70*x[41] + 150*x[42] + 110*x[43] + 70*x[44] + 150*x[45])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
