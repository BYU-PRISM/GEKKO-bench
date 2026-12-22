"""pooling_adhya2stp

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         NLP, minimize
Solver size:  81 variables (0 integer), 79 equations, 35 slacks
Model:        46 variables, 79 constraints (44 equalities), 242 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -549.8030502, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       pooling_adhya2stp.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=75) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x.append(m.Var(0, lb=0, ub=10))
    x += [m.Var(0, lb=0, ub=1) for _ in range(13)]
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
    x.append(m.Var(0, lb=0, ub=10))
    m.Equation(x[26] - x[13]*x[5] == 0)
    m.Equation(x[27] - x[13]*x[6] == 0)
    m.Equation(x[28] - x[13]*x[7] == 0)
    m.Equation(x[29] - x[13]*x[8] == 0)
    m.Equation(x[30] - x[14]*x[5] == 0)
    m.Equation(x[31] - x[14]*x[6] == 0)
    m.Equation(x[32] - x[14]*x[7] == 0)
    m.Equation(x[33] - x[14]*x[8] == 0)
    m.Equation(x[34] - x[15]*x[9] == 0)
    m.Equation(x[35] - x[15]*x[10] == 0)
    m.Equation(x[36] - x[15]*x[11] == 0)
    m.Equation(x[37] - x[15]*x[12] == 0)
    m.Equation(x[38] - x[16]*x[9] == 0)
    m.Equation(x[39] - x[16]*x[10] == 0)
    m.Equation(x[40] - x[16]*x[11] == 0)
    m.Equation(x[41] - x[16]*x[12] == 0)
    m.Equation(x[42] - x[17]*x[9] == 0)
    m.Equation(x[43] - x[17]*x[10] == 0)
    m.Equation(x[44] - x[17]*x[11] == 0)
    m.Equation(x[45] - x[17]*x[12] == 0)
    m.Equation(x[26] - x[18]*x[0] == 0)
    m.Equation(x[27] - x[19]*x[0] == 0)
    m.Equation(x[28] - x[20]*x[0] == 0)
    m.Equation(x[29] - x[21]*x[0] == 0)
    m.Equation(x[30] - x[18]*x[1] == 0)
    m.Equation(x[31] - x[19]*x[1] == 0)
    m.Equation(x[32] - x[20]*x[1] == 0)
    m.Equation(x[33] - x[21]*x[1] == 0)
    m.Equation(x[34] - x[22]*x[2] == 0)
    m.Equation(x[35] - x[23]*x[2] == 0)
    m.Equation(x[36] - x[24]*x[2] == 0)
    m.Equation(x[37] - x[25]*x[2] == 0)
    m.Equation(x[38] - x[22]*x[3] == 0)
    m.Equation(x[39] - x[23]*x[3] == 0)
    m.Equation(x[40] - x[24]*x[3] == 0)
    m.Equation(x[41] - x[25]*x[3] == 0)
    m.Equation(x[42] - x[22]*x[4] == 0)
    m.Equation(x[43] - x[23]*x[4] == 0)
    m.Equation(x[44] - x[24]*x[4] == 0)
    m.Equation(x[45] - x[25]*x[4] == 0)
    m.Equation(x[26] + x[27] + x[28] + x[29] <= 75)
    m.Equation(x[30] + x[31] + x[32] + x[33] <= 75)
    m.Equation(x[34] + x[35] + x[36] + x[37] <= 75)
    m.Equation(x[38] + x[39] + x[40] + x[41] <= 75)
    m.Equation(x[42] + x[43] + x[44] + x[45] <= 75)
    m.Equation(x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32] + x[33] <= 75)
    m.Equation(x[34] + x[35] + x[36] + x[37] + x[38] + x[39] + x[40] + x[41] + x[42] + x[43] + x[44] + x[45] <= 75)
    m.Equation(x[26] + x[30] + x[34] + x[38] + x[42] <= 10)
    m.Equation(x[27] + x[31] + x[35] + x[39] + x[43] <= 25)
    m.Equation(x[28] + x[32] + x[36] + x[40] + x[44] <= 30)
    m.Equation(x[29] + x[33] + x[37] + x[41] + x[45] <= 10)
    m.Equation(x[30] - 2*x[26] + x[34] - 2*x[42] <= 0)
    m.Equation(3*x[26] - 2*x[30] + 2.5*x[34] - 0.3*x[42] <= 0)
    m.Equation(0.75*x[26] - 0.25*x[30] - 0.25*x[34] - 0.25*x[38] + 0.75*x[42] <= 0)
    m.Equation(1.25*x[30] - 0.25*x[26] + 0.15*x[34] + 0.25*x[38] + 0.85*x[42] <= 0)
    m.Equation(x[34] - x[26] - 2*x[30] - 3*x[38] - 3*x[42] <= 0)
    m.Equation(4*x[26] - x[30] + 5*x[34] - x[38] + 2*x[42] <= 0)
    m.Equation(-(3*x[27]) - x[39] - 3*x[43] <= 0)
    m.Equation(3.5*x[27] - 1.5*x[31] + 3*x[35] + 0.5*x[39] + 0.2*x[43] <= 0)
    m.Equation(0.5*x[27] - 0.5*x[31] - 0.5*x[35] - 0.5*x[39] + 0.5*x[43] <= 0)
    m.Equation(0.5*x[31] - x[27] - 0.6*x[35] - 0.5*x[39] + 0.1*x[43] <= 0)
    m.Equation(-(2*x[27]) - 3*x[31] - 4*x[39] - 4*x[43] <= 0)
    m.Equation(3*x[27] - 2*x[31] + 4*x[35] - 2*x[39] + x[43] <= 0)
    m.Equation(2.5*x[32] - 0.5*x[28] + 2.5*x[36] + 1.5*x[40] - 0.5*x[44] <= 0)
    m.Equation(0.5*x[28] - 4.5*x[32] - 2.5*x[40] - 2.8*x[44] <= 0)
    m.Equation(0.1*x[28] - 0.9*x[32] - 0.9*x[36] - 0.9*x[40] + 0.1*x[44] <= 0)
    m.Equation(1.2*x[32] - 0.3*x[28] + 0.1*x[36] + 0.2*x[40] + 0.8*x[44] <= 0)
    m.Equation(-(2*x[28]) - 3*x[32] - 4*x[40] - 4*x[44] <= 0)
    m.Equation(3*x[28] - 2*x[32] + 4*x[36] - 2*x[40] + x[44] <= 0)
    m.Equation(x[33] - 2*x[29] + x[37] - 2*x[45] <= 0)
    m.Equation(2*x[29] - 3*x[33] + 1.5*x[37] - x[41] - 1.3*x[45] <= 0)
    m.Equation(-x[33] - x[37] - x[41] <= 0)
    m.Equation(0.2*x[33] - 1.3*x[29] - 0.9*x[37] - 0.8*x[41] - 0.2*x[45] <= 0)
    m.Equation(-(3*x[29]) - 4*x[33] - x[37] - 5*x[41] - 5*x[45] <= 0)
    m.Equation(3*x[29] - 2*x[33] + 4*x[37] - 2*x[41] + x[45] <= 0)
    m.Equation(x[13] + x[14] == 1)
    m.Equation(x[15] + x[16] + x[17] == 1)
    m.Equation(x[18] + x[19] + x[20] + x[21] == 1)
    m.Equation(x[22] + x[23] + x[24] + x[25] == 1)
    m.Minimize(-(9*x[26]) - 18*x[27] - 8*x[28] - 3*x[29] - 13*x[30] - 22*x[31] - 12*x[32] - 7*x[33] - 14*x[34]
        - 23*x[35] - 13*x[36] - 8*x[37] - 6*x[38] - 15*x[39] - 5*x[40] - 11*x[42] - 20*x[43] - 10*x[44]
        - 5*x[45])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
