"""pooling_adhya3pq

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         NLP, minimize
Solver size:  91 variables (0 integer), 74 equations, 39 slacks
Model:        52 variables, 74 constraints (35 equalities), 345 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -561.0446875, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       pooling_adhya3pq.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x.append(m.Var(0, lb=0, ub=10))
    m.Equation(x[20] - x[0]*x[8] == 0)
    m.Equation(x[21] - x[0]*x[9] == 0)
    m.Equation(x[22] - x[0]*x[10] == 0)
    m.Equation(x[23] - x[0]*x[11] == 0)
    m.Equation(x[24] - x[1]*x[8] == 0)
    m.Equation(x[25] - x[1]*x[9] == 0)
    m.Equation(x[26] - x[1]*x[10] == 0)
    m.Equation(x[27] - x[1]*x[11] == 0)
    m.Equation(x[28] - x[2]*x[12] == 0)
    m.Equation(x[29] - x[2]*x[13] == 0)
    m.Equation(x[30] - x[2]*x[14] == 0)
    m.Equation(x[31] - x[2]*x[15] == 0)
    m.Equation(x[32] - x[3]*x[12] == 0)
    m.Equation(x[33] - x[3]*x[13] == 0)
    m.Equation(x[34] - x[3]*x[14] == 0)
    m.Equation(x[35] - x[3]*x[15] == 0)
    m.Equation(x[36] - x[4]*x[12] == 0)
    m.Equation(x[37] - x[4]*x[13] == 0)
    m.Equation(x[38] - x[4]*x[14] == 0)
    m.Equation(x[39] - x[4]*x[15] == 0)
    m.Equation(x[40] - x[5]*x[16] == 0)
    m.Equation(x[41] - x[5]*x[17] == 0)
    m.Equation(x[42] - x[5]*x[18] == 0)
    m.Equation(x[43] - x[5]*x[19] == 0)
    m.Equation(x[44] - x[6]*x[16] == 0)
    m.Equation(x[45] - x[6]*x[17] == 0)
    m.Equation(x[46] - x[6]*x[18] == 0)
    m.Equation(x[47] - x[6]*x[19] == 0)
    m.Equation(x[48] - x[7]*x[16] == 0)
    m.Equation(x[49] - x[7]*x[17] == 0)
    m.Equation(x[50] - x[7]*x[18] == 0)
    m.Equation(x[51] - x[7]*x[19] == 0)
    m.Equation(x[20] + x[21] + x[22] + x[23] <= 75)
    m.Equation(x[24] + x[25] + x[26] + x[27] <= 75)
    m.Equation(x[28] + x[29] + x[30] + x[31] <= 75)
    m.Equation(x[32] + x[33] + x[34] + x[35] <= 75)
    m.Equation(x[36] + x[37] + x[38] + x[39] <= 75)
    m.Equation(x[40] + x[41] + x[42] + x[43] <= 75)
    m.Equation(x[44] + x[45] + x[46] + x[47] <= 75)
    m.Equation(x[48] + x[49] + x[50] + x[51] <= 75)
    m.Equation(x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] <= 75)
    m.Equation(x[28] + x[29] + x[30] + x[31] + x[32] + x[33] + x[34] + x[35] + x[36] + x[37] + x[38] + x[39] <= 75)
    m.Equation(x[40] + x[41] + x[42] + x[43] + x[44] + x[45] + x[46] + x[47] + x[48] + x[49] + x[50] + x[51] <= 75)
    m.Equation(x[20] + x[24] + x[28] + x[32] + x[36] + x[40] + x[44] + x[48] <= 10)
    m.Equation(x[21] + x[25] + x[29] + x[33] + x[37] + x[41] + x[45] + x[49] <= 25)
    m.Equation(x[22] + x[26] + x[30] + x[34] + x[38] + x[42] + x[46] + x[50] <= 30)
    m.Equation(x[23] + x[27] + x[31] + x[35] + x[39] + x[43] + x[47] + x[51] <= 10)
    m.Equation(x[24] - 2*x[20] + x[28] - 2*x[36] - 1.2*x[40] + 2*x[44] <= 0)
    m.Equation(3*x[20] - 2*x[24] + 2.5*x[28] - 0.3*x[36] - 0.3*x[40] - 2*x[44] <= 0)
    m.Equation(0.75*x[20] - 0.25*x[24] - 0.25*x[28] - 0.25*x[32] + 0.75*x[36] + 0.75*x[40] - 1.55*x[44] - 0.25*x[48] <= 0)
    m.Equation(1.25*x[24] - 0.25*x[20] + 0.15*x[28] + 0.25*x[32] + 0.85*x[36] + 2.75*x[40] + 2.15*x[44] + 0.25*x[48] <= 0)
    m.Equation(x[28] - x[20] - 2*x[24] - 3*x[32] - 3*x[36] + 0.0999999999999996*x[40] - 2.5*x[44] - x[48] <= 0)
    m.Equation(4*x[20] - x[24] + 5*x[28] - x[32] + 2*x[36] - 2*x[40] - 2.1*x[44] - 3*x[48] <= 0)
    m.Equation(x[45] - 3*x[21] - x[33] - 3*x[37] - 2.2*x[41] - x[49] <= 0)
    m.Equation(3.5*x[21] - 1.5*x[25] + 3*x[29] + 0.5*x[33] + 0.2*x[37] + 0.2*x[41] - 1.5*x[45] + 0.5*x[49] <= 0)
    m.Equation(0.5*x[21] - 0.5*x[25] - 0.5*x[29] - 0.5*x[33] + 0.5*x[37] + 0.5*x[41] - 1.8*x[45] - 0.5*x[49] <= 0)
    m.Equation(0.5*x[25] - x[21] - 0.6*x[29] - 0.5*x[33] + 0.1*x[37] + 2*x[41] + 1.4*x[45] - 0.5*x[49] <= 0)
    m.Equation(-(2*x[21]) - 3*x[25] - 4*x[33] - 4*x[37] - 0.9*x[41] - 3.5*x[45] - 2*x[49] <= 0)
    m.Equation(3*x[21] - 2*x[25] + 4*x[29] - 2*x[33] + x[37] - 3*x[41] - 3.1*x[45] - 4*x[49] <= 0)
    m.Equation(2.5*x[26] - 0.5*x[22] + 2.5*x[30] + 1.5*x[34] - 0.5*x[38] + 0.3*x[42] + 3.5*x[46] + 1.5*x[50] <= 0)
    m.Equation(0.5*x[22] - 4.5*x[26] - 2.5*x[34] - 2.8*x[38] - 2.8*x[42] - 4.5*x[46] - 2.5*x[50] <= 0)
    m.Equation(0.1*x[22] - 0.9*x[26] - 0.9*x[30] - 0.9*x[34] + 0.1*x[38] + 0.1*x[42] - 2.2*x[46] - 0.9*x[50] <= 0)
    m.Equation(1.2*x[26] - 0.3*x[22] + 0.1*x[30] + 0.2*x[34] + 0.8*x[38] + 2.7*x[42] + 2.1*x[46] + 0.2*x[50] <= 0)
    m.Equation(-(2*x[22]) - 3*x[26] - 4*x[34] - 4*x[38] - 0.9*x[42] - 3.5*x[46] - 2*x[50] <= 0)
    m.Equation(3*x[22] - 2*x[26] + 4*x[30] - 2*x[34] + x[38] - 3*x[42] - 3.1*x[46] - 4*x[50] <= 0)
    m.Equation(x[27] - 2*x[23] + x[31] - 2*x[39] - 1.2*x[43] + 2*x[47] <= 0)
    m.Equation(2*x[23] - 3*x[27] + 1.5*x[31] - x[35] - 1.3*x[39] - 1.3*x[43] - 3*x[47] - x[51] <= 0)
    m.Equation(-x[27] - x[31] - x[35] - 2.3*x[47] - x[51] <= 0)
    m.Equation(0.2*x[27] - 1.3*x[23] - 0.9*x[31] - 0.8*x[35] - 0.2*x[39] + 1.7*x[43] + 1.1*x[47] - 0.8*x[51] <= 0)
    m.Equation(x[31] - x[23] - 2*x[27] - 3*x[35] - 3*x[39] + 0.0999999999999996*x[43] - 2.5*x[47] - x[51] <= 0)
    m.Equation(3*x[23] - 2*x[27] + 4*x[31] - 2*x[35] + x[39] - 3*x[43] - 3.1*x[47] - 4*x[51] <= 0)
    m.Equation(x[0] + x[1] == 1)
    m.Equation(x[2] + x[3] + x[4] == 1)
    m.Equation(x[5] + x[6] + x[7] == 1)
    m.Minimize(x[51] - 9*x[20] - 18*x[21] - 8*x[22] - 3*x[23] - 13*x[24] - 22*x[25] - 12*x[26] - 7*x[27] - 14*x[28]
        - 23*x[29] - 13*x[30] - 8*x[31] - 6*x[32] - 15*x[33] - 5*x[34] - 11*x[36] - 20*x[37] - 10*x[38]
        - 5*x[39] - 11*x[40] - 20*x[41] - 10*x[42] - 5*x[43] - 7*x[44] - 16*x[45] - 6*x[46] - x[47]
        - 5*x[48] - 14*x[49] - 4*x[50])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
