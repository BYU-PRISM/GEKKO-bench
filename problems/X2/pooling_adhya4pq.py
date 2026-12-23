"""pooling_adhya4pq

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         NLP, minimize
Solver size:  93 variables (0 integer), 77 equations, 35 slacks
Model:        58 variables, 77 constraints (42 equalities), 350 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -877.6457399, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       pooling_adhya4pq.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=15))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=15) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=15) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=15) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=15) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=15) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=15) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=15) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=15) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=15) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(0, lb=0, ub=15))
    m.Equation(x[18] - x[0]*x[8] == 0)
    m.Equation(x[19] - x[0]*x[9] == 0)
    m.Equation(x[20] - x[0]*x[10] == 0)
    m.Equation(x[21] - x[0]*x[11] == 0)
    m.Equation(x[22] - x[0]*x[12] == 0)
    m.Equation(x[23] - x[1]*x[8] == 0)
    m.Equation(x[24] - x[1]*x[9] == 0)
    m.Equation(x[25] - x[1]*x[10] == 0)
    m.Equation(x[26] - x[1]*x[11] == 0)
    m.Equation(x[27] - x[1]*x[12] == 0)
    m.Equation(x[28] - x[2]*x[8] == 0)
    m.Equation(x[29] - x[2]*x[9] == 0)
    m.Equation(x[30] - x[2]*x[10] == 0)
    m.Equation(x[31] - x[2]*x[11] == 0)
    m.Equation(x[32] - x[2]*x[12] == 0)
    m.Equation(x[33] - x[3]*x[8] == 0)
    m.Equation(x[34] - x[3]*x[9] == 0)
    m.Equation(x[35] - x[3]*x[10] == 0)
    m.Equation(x[36] - x[3]*x[11] == 0)
    m.Equation(x[37] - x[3]*x[12] == 0)
    m.Equation(x[38] - x[4]*x[13] == 0)
    m.Equation(x[39] - x[4]*x[14] == 0)
    m.Equation(x[40] - x[4]*x[15] == 0)
    m.Equation(x[41] - x[4]*x[16] == 0)
    m.Equation(x[42] - x[4]*x[17] == 0)
    m.Equation(x[43] - x[5]*x[13] == 0)
    m.Equation(x[44] - x[5]*x[14] == 0)
    m.Equation(x[45] - x[5]*x[15] == 0)
    m.Equation(x[46] - x[5]*x[16] == 0)
    m.Equation(x[47] - x[5]*x[17] == 0)
    m.Equation(x[48] - x[6]*x[13] == 0)
    m.Equation(x[49] - x[6]*x[14] == 0)
    m.Equation(x[50] - x[6]*x[15] == 0)
    m.Equation(x[51] - x[6]*x[16] == 0)
    m.Equation(x[52] - x[6]*x[17] == 0)
    m.Equation(x[53] - x[7]*x[13] == 0)
    m.Equation(x[54] - x[7]*x[14] == 0)
    m.Equation(x[55] - x[7]*x[15] == 0)
    m.Equation(x[56] - x[7]*x[16] == 0)
    m.Equation(x[57] - x[7]*x[17] == 0)
    m.Equation(x[18] + x[19] + x[20] + x[21] + x[22] <= 85)
    m.Equation(x[23] + x[24] + x[25] + x[26] + x[27] <= 85)
    m.Equation(x[28] + x[29] + x[30] + x[31] + x[32] <= 85)
    m.Equation(x[33] + x[34] + x[35] + x[36] + x[37] <= 85)
    m.Equation(x[38] + x[39] + x[40] + x[41] + x[42] <= 85)
    m.Equation(x[43] + x[44] + x[45] + x[46] + x[47] <= 85)
    m.Equation(x[48] + x[49] + x[50] + x[51] + x[52] <= 85)
    m.Equation(x[53] + x[54] + x[55] + x[56] + x[57] <= 85)
    m.Equation(x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29] + x[30]
        + x[31] + x[32] + x[33] + x[34] + x[35] + x[36] + x[37] <= 85)
    m.Equation(x[38] + x[39] + x[40] + x[41] + x[42] + x[43] + x[44] + x[45] + x[46] + x[47] + x[48] + x[49] + x[50]
        + x[51] + x[52] + x[53] + x[54] + x[55] + x[56] + x[57] <= 85)
    m.Equation(x[18] + x[23] + x[28] + x[33] + x[38] + x[43] + x[48] + x[53] <= 15)
    m.Equation(x[19] + x[24] + x[29] + x[34] + x[39] + x[44] + x[49] + x[54] <= 25)
    m.Equation(x[20] + x[25] + x[30] + x[35] + x[40] + x[45] + x[50] + x[55] <= 10)
    m.Equation(x[21] + x[26] + x[31] + x[36] + x[41] + x[46] + x[51] + x[56] <= 20)
    m.Equation(x[22] + x[27] + x[32] + x[37] + x[42] + x[47] + x[52] + x[57] <= 15)
    m.Equation(0.2*x[23] - 0.7*x[18] + 0.3*x[33] + 0.4*x[38] + 0.3*x[48] + 0.2*x[53] <= 0)
    m.Equation(0.2*x[18] + 0.1*x[23] + 0.2*x[28] - 0.5*x[33] + 0.1*x[38] - 0.6*x[43] - 0.2*x[48]
        - 0.0999999999999999*x[53] <= 0)
    m.Equation(0.3*x[23] - 0.0999999999999999*x[18] + 0.3*x[33] + 0.2*x[38] + 0.1*x[48] - 0.2*x[53] <= 0)
    m.Equation(0.3*x[38] - 0.7*x[18] - 0.0999999999999999*x[23] - 0.3*x[28] - 0.4*x[33] + 0.3*x[43] - 0.2*x[48]
        - 0.0999999999999999*x[53] <= 0)
    m.Equation(0.1*x[34] - 0.9*x[19] - 0.2*x[29] + 0.2*x[39] - 0.2*x[44] + 0.1*x[49] <= 0)
    m.Equation(0.6*x[19] + 0.5*x[24] + 0.6*x[29] - 0.1*x[34] + 0.5*x[39] - 0.2*x[44] + 0.2*x[49] + 0.3*x[54] <= 0)
    m.Equation(-(0.5*x[19]) - 0.1*x[24] - 0.4*x[29] - 0.1*x[34] - 0.2*x[39] - 0.4*x[44] - 0.3*x[49] - 0.6*x[54] <= 0)
    m.Equation(0.2*x[24] - 0.4*x[19] - 0.0999999999999999*x[34] + 0.6*x[39] + 0.6*x[44] + 0.1*x[49] + 0.2*x[54] <= 0)
    m.Equation(0.0999999999999999*x[25] - 0.8*x[20] - 0.1*x[30] + 0.2*x[35] + 0.3*x[40] - 0.1*x[45] + 0.2*x[50]
        + 0.0999999999999999*x[55] <= 0)
    m.Equation(0.6*x[20] + 0.5*x[25] + 0.6*x[30] - 0.1*x[35] + 0.5*x[40] - 0.2*x[45] + 0.2*x[50] + 0.3*x[55] <= 0)
    m.Equation(-(0.6*x[20]) - 0.2*x[25] - 0.5*x[30] - 0.2*x[35] - 0.3*x[40] - 0.5*x[45] - 0.4*x[50] - 0.7*x[55] <= 0)
    m.Equation(0.1*x[40] - 0.9*x[20] - 0.3*x[25] - 0.5*x[30] - 0.6*x[35] + 0.1*x[45] - 0.4*x[50] - 0.3*x[55] <= 0)
    m.Equation(0.2*x[26] - 0.7*x[21] + 0.3*x[36] + 0.4*x[41] + 0.3*x[51] + 0.2*x[56] <= 0)
    m.Equation(0.8*x[21] + 0.7*x[26] + 0.8*x[31] + 0.0999999999999999*x[36] + 0.7*x[41] + 0.4*x[51] + 0.5*x[56] <= 0)
    m.Equation(-(0.4*x[21]) - 0.3*x[31] - 0.0999999999999999*x[41] - 0.3*x[46] - 0.2*x[51] - 0.5*x[56] <= 0)
    m.Equation(0.4*x[41] - 0.6*x[21] - 0.2*x[31] - 0.3*x[36] + 0.4*x[46] - 0.1*x[51] <= 0)
    m.Equation(-(1.1*x[22]) - 0.2*x[27] - 0.4*x[32] - 0.1*x[37] - 0.4*x[47] - 0.1*x[52] - 0.2*x[57] <= 0)
    m.Equation(-(0.0999999999999999*x[27]) - 0.7*x[37] - 0.0999999999999999*x[42] - 0.8*x[47] - 0.4*x[52] - 0.3*x[57] <= 0)
    m.Equation(-(0.7*x[22]) - 0.3*x[27] - 0.6*x[32] - 0.3*x[37] - 0.4*x[42] - 0.6*x[47] - 0.5*x[52] - 0.8*x[57] <= 0)
    m.Equation(-(1.5*x[22]) - 0.9*x[27] - 1.1*x[32] - 1.2*x[37] - 0.5*x[42] - 0.5*x[47] - x[52] - 0.9*x[57] <= 0)
    m.Equation(x[0] + x[1] + x[2] + x[3] == 1)
    m.Equation(x[4] + x[5] + x[6] + x[7] == 1)
    m.Minimize(5*x[18] - 10*x[19] - 15*x[20] + 9*x[21] + 5*x[22] - 3*x[23] - 18*x[24] - 23*x[25] + x[26] - 3*x[27]
        - 6*x[28] - 21*x[29] - 26*x[30] - 2*x[31] - 6*x[32] - 5*x[33] - 20*x[34] - 25*x[35] - x[36]
        - 5*x[37] - 4*x[38] - 19*x[39] - 24*x[40] - 4*x[42] - 7*x[43] - 22*x[44] - 27*x[45] - 3*x[46]
        - 7*x[47] - 5*x[48] - 20*x[49] - 25*x[50] - x[51] - 5*x[52] - 5*x[53] - 20*x[54] - 25*x[55]
        - x[56] - 5*x[57])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
