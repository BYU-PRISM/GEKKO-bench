"""pooling_adhya2pq

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         NLP, minimize
Solver size:  68 variables (0 integer), 57 equations, 35 slacks
Model:        33 variables, 57 constraints (22 equalities), 214 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -549.8030502, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       pooling_adhya2pq.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1) for _ in range(5)]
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
    x.append(m.Var(0, lb=0, ub=10))
    m.Equation(x[13] - x[0]*x[5] == 0)
    m.Equation(x[14] - x[0]*x[6] == 0)
    m.Equation(x[15] - x[0]*x[7] == 0)
    m.Equation(x[16] - x[0]*x[8] == 0)
    m.Equation(x[17] - x[1]*x[5] == 0)
    m.Equation(x[18] - x[1]*x[6] == 0)
    m.Equation(x[19] - x[1]*x[7] == 0)
    m.Equation(x[20] - x[1]*x[8] == 0)
    m.Equation(x[21] - x[2]*x[9] == 0)
    m.Equation(x[22] - x[2]*x[10] == 0)
    m.Equation(x[23] - x[2]*x[11] == 0)
    m.Equation(x[24] - x[2]*x[12] == 0)
    m.Equation(x[25] - x[3]*x[9] == 0)
    m.Equation(x[26] - x[3]*x[10] == 0)
    m.Equation(x[27] - x[3]*x[11] == 0)
    m.Equation(x[28] - x[3]*x[12] == 0)
    m.Equation(x[29] - x[4]*x[9] == 0)
    m.Equation(x[30] - x[4]*x[10] == 0)
    m.Equation(x[31] - x[4]*x[11] == 0)
    m.Equation(x[32] - x[4]*x[12] == 0)
    m.Equation(x[13] + x[14] + x[15] + x[16] <= 75)
    m.Equation(x[17] + x[18] + x[19] + x[20] <= 75)
    m.Equation(x[21] + x[22] + x[23] + x[24] <= 75)
    m.Equation(x[25] + x[26] + x[27] + x[28] <= 75)
    m.Equation(x[29] + x[30] + x[31] + x[32] <= 75)
    m.Equation(x[13] + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[20] <= 75)
    m.Equation(x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32] <= 75)
    m.Equation(x[13] + x[17] + x[21] + x[25] + x[29] <= 10)
    m.Equation(x[14] + x[18] + x[22] + x[26] + x[30] <= 25)
    m.Equation(x[15] + x[19] + x[23] + x[27] + x[31] <= 30)
    m.Equation(x[16] + x[20] + x[24] + x[28] + x[32] <= 10)
    m.Equation(x[17] - 2*x[13] + x[21] - 2*x[29] <= 0)
    m.Equation(3*x[13] - 2*x[17] + 2.5*x[21] - 0.3*x[29] <= 0)
    m.Equation(0.75*x[13] - 0.25*x[17] - 0.25*x[21] - 0.25*x[25] + 0.75*x[29] <= 0)
    m.Equation(1.25*x[17] - 0.25*x[13] + 0.15*x[21] + 0.25*x[25] + 0.85*x[29] <= 0)
    m.Equation(x[21] - x[13] - 2*x[17] - 3*x[25] - 3*x[29] <= 0)
    m.Equation(4*x[13] - x[17] + 5*x[21] - x[25] + 2*x[29] <= 0)
    m.Equation(-(3*x[14]) - x[26] - 3*x[30] <= 0)
    m.Equation(3.5*x[14] - 1.5*x[18] + 3*x[22] + 0.5*x[26] + 0.2*x[30] <= 0)
    m.Equation(0.5*x[14] - 0.5*x[18] - 0.5*x[22] - 0.5*x[26] + 0.5*x[30] <= 0)
    m.Equation(0.5*x[18] - x[14] - 0.6*x[22] - 0.5*x[26] + 0.1*x[30] <= 0)
    m.Equation(-(2*x[14]) - 3*x[18] - 4*x[26] - 4*x[30] <= 0)
    m.Equation(3*x[14] - 2*x[18] + 4*x[22] - 2*x[26] + x[30] <= 0)
    m.Equation(2.5*x[19] - 0.5*x[15] + 2.5*x[23] + 1.5*x[27] - 0.5*x[31] <= 0)
    m.Equation(0.5*x[15] - 4.5*x[19] - 2.5*x[27] - 2.8*x[31] <= 0)
    m.Equation(0.1*x[15] - 0.9*x[19] - 0.9*x[23] - 0.9*x[27] + 0.1*x[31] <= 0)
    m.Equation(1.2*x[19] - 0.3*x[15] + 0.1*x[23] + 0.2*x[27] + 0.8*x[31] <= 0)
    m.Equation(-(2*x[15]) - 3*x[19] - 4*x[27] - 4*x[31] <= 0)
    m.Equation(3*x[15] - 2*x[19] + 4*x[23] - 2*x[27] + x[31] <= 0)
    m.Equation(x[20] - 2*x[16] + x[24] - 2*x[32] <= 0)
    m.Equation(2*x[16] - 3*x[20] + 1.5*x[24] - x[28] - 1.3*x[32] <= 0)
    m.Equation(-x[20] - x[24] - x[28] <= 0)
    m.Equation(0.2*x[20] - 1.3*x[16] - 0.9*x[24] - 0.8*x[28] - 0.2*x[32] <= 0)
    m.Equation(-(3*x[16]) - 4*x[20] - x[24] - 5*x[28] - 5*x[32] <= 0)
    m.Equation(3*x[16] - 2*x[20] + 4*x[24] - 2*x[28] + x[32] <= 0)
    m.Equation(x[0] + x[1] == 1)
    m.Equation(x[2] + x[3] + x[4] == 1)
    m.Minimize(-(9*x[13]) - 18*x[14] - 8*x[15] - 3*x[16] - 13*x[17] - 22*x[18] - 12*x[19] - 7*x[20] - 14*x[21]
        - 23*x[22] - 13*x[23] - 8*x[24] - 6*x[25] - 15*x[26] - 5*x[27] - 11*x[29] - 20*x[30] - 10*x[31]
        - 5*x[32])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
