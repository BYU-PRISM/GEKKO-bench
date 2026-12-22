"""ex1266a

Set:          X1, SHOT test sets
Application:  Trim loss minimization problem
Type:         MINLP, minimize
Solver size:  101 variables (48 integer), 53 equations, 53 slacks
Model:        48 variables, 53 constraints (0 equalities), 229 linear or quadratic nonzeros
Features:     nonconvex; pure binary and integer; inequality constraints only; quadratic constraints
Reference:    16.3, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex1266a.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(1, lb=0, ub=5, integer=integer))
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(5)]
    x.append(m.Var(2, lb=0, ub=5, integer=integer))
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(6)]
    x.append(m.Var(2, lb=0, ub=5, integer=integer))
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(5)]
    x.append(m.Var(1, lb=0, ub=5, integer=integer))
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(5)]
    x.append(m.Var(2, lb=0, ub=5, integer=integer))
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(4)]
    x.append(m.Var(1, lb=0, ub=5, integer=integer))
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(5)]
    x.append(m.Var(8, lb=0, ub=15, integer=integer))
    x.append(m.Var(7, lb=0, ub=12, integer=integer))
    x.append(m.Var(0, lb=0, ub=8, integer=integer))
    x.append(m.Var(0, lb=0, ub=7, integer=integer))
    x.append(m.Var(0, lb=0, ub=4, integer=integer))
    x.append(m.Var(0, lb=0, ub=2, integer=integer))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    m.Equation(x[36]*x[0] + x[37]*x[1] + x[38]*x[2] + x[39]*x[3] + x[40]*x[4] + x[41]*x[5] >= 8)
    m.Equation(x[36]*x[6] + x[37]*x[7] + x[38]*x[8] + x[39]*x[9] + x[40]*x[10] + x[41]*x[11] >= 16)
    m.Equation(x[36]*x[12] + x[37]*x[13] + x[38]*x[14] + x[39]*x[15] + x[40]*x[16] + x[41]*x[17] >= 12)
    m.Equation(x[36]*x[18] + x[37]*x[19] + x[38]*x[20] + x[39]*x[21] + x[40]*x[22] + x[41]*x[23] >= 7)
    m.Equation(x[36]*x[24] + x[37]*x[25] + x[38]*x[26] + x[39]*x[27] + x[40]*x[28] + x[41]*x[29] >= 14)
    m.Equation(x[36]*x[30] + x[37]*x[31] + x[38]*x[32] + x[39]*x[33] + x[40]*x[34] + x[41]*x[35] >= 16)
    m.Equation(2100*x[42] - 330*x[0] - 360*x[6] - 380*x[12] - 430*x[18] - 490*x[24] - 530*x[30] <= 0)
    m.Equation(2100*x[43] - 330*x[1] - 360*x[7] - 380*x[13] - 430*x[19] - 490*x[25] - 530*x[31] <= 0)
    m.Equation(2100*x[44] - 330*x[2] - 360*x[8] - 380*x[14] - 430*x[20] - 490*x[26] - 530*x[32] <= 0)
    m.Equation(2100*x[45] - 330*x[3] - 360*x[9] - 380*x[15] - 430*x[21] - 490*x[27] - 530*x[33] <= 0)
    m.Equation(2100*x[46] - 330*x[4] - 360*x[10] - 380*x[16] - 430*x[22] - 490*x[28] - 530*x[34] <= 0)
    m.Equation(2100*x[47] - 330*x[5] - 360*x[11] - 380*x[17] - 430*x[23] - 490*x[29] - 530*x[35] <= 0)
    m.Equation(330*x[0] + 360*x[6] + 380*x[12] + 430*x[18] + 490*x[24] + 530*x[30] - 2200*x[42] <= 0)
    m.Equation(330*x[1] + 360*x[7] + 380*x[13] + 430*x[19] + 490*x[25] + 530*x[31] - 2200*x[43] <= 0)
    m.Equation(330*x[2] + 360*x[8] + 380*x[14] + 430*x[20] + 490*x[26] + 530*x[32] - 2200*x[44] <= 0)
    m.Equation(330*x[3] + 360*x[9] + 380*x[15] + 430*x[21] + 490*x[27] + 530*x[33] - 2200*x[45] <= 0)
    m.Equation(330*x[4] + 360*x[10] + 380*x[16] + 430*x[22] + 490*x[28] + 530*x[34] - 2200*x[46] <= 0)
    m.Equation(330*x[5] + 360*x[11] + 380*x[17] + 430*x[23] + 490*x[29] + 530*x[35] - 2200*x[47] <= 0)
    m.Equation(x[42] - x[0] - x[6] - x[12] - x[18] - x[24] - x[30] <= 0)
    m.Equation(x[43] - x[1] - x[7] - x[13] - x[19] - x[25] - x[31] <= 0)
    m.Equation(x[44] - x[2] - x[8] - x[14] - x[20] - x[26] - x[32] <= 0)
    m.Equation(x[45] - x[3] - x[9] - x[15] - x[21] - x[27] - x[33] <= 0)
    m.Equation(x[46] - x[4] - x[10] - x[16] - x[22] - x[28] - x[34] <= 0)
    m.Equation(x[47] - x[5] - x[11] - x[17] - x[23] - x[29] - x[35] <= 0)
    m.Equation(x[0] + x[6] + x[12] + x[18] + x[24] + x[30] - 5*x[42] <= 0)
    m.Equation(x[1] + x[7] + x[13] + x[19] + x[25] + x[31] - 5*x[43] <= 0)
    m.Equation(x[2] + x[8] + x[14] + x[20] + x[26] + x[32] - 5*x[44] <= 0)
    m.Equation(x[3] + x[9] + x[15] + x[21] + x[27] + x[33] - 5*x[45] <= 0)
    m.Equation(x[4] + x[10] + x[16] + x[22] + x[28] + x[34] - 5*x[46] <= 0)
    m.Equation(x[5] + x[11] + x[17] + x[23] + x[29] + x[35] - 5*x[47] <= 0)
    m.Equation(x[42] - x[36] <= 0)
    m.Equation(x[43] - x[37] <= 0)
    m.Equation(x[44] - x[38] <= 0)
    m.Equation(x[45] - x[39] <= 0)
    m.Equation(x[46] - x[40] <= 0)
    m.Equation(x[47] - x[41] <= 0)
    m.Equation(x[36] - 15*x[42] <= 0)
    m.Equation(x[37] - 12*x[43] <= 0)
    m.Equation(x[38] - 8*x[44] <= 0)
    m.Equation(x[39] - 7*x[45] <= 0)
    m.Equation(x[40] - 4*x[46] <= 0)
    m.Equation(x[41] - 2*x[47] <= 0)
    m.Equation(x[36] + x[37] + x[38] + x[39] + x[40] + x[41] >= 16)
    m.Equation(x[43] - x[42] <= 0)
    m.Equation(x[44] - x[43] <= 0)
    m.Equation(x[45] - x[44] <= 0)
    m.Equation(x[46] - x[45] <= 0)
    m.Equation(x[47] - x[46] <= 0)
    m.Equation(x[37] - x[36] <= 0)
    m.Equation(x[38] - x[37] <= 0)
    m.Equation(x[39] - x[38] <= 0)
    m.Equation(x[40] - x[39] <= 0)
    m.Equation(x[41] - x[40] <= 0)
    m.Minimize(0.1*x[42] + 0.2*x[43] + 0.3*x[44] + 0.4*x[45] + 0.5*x[46] + x[36] + x[37] + x[38] + x[39] + x[40]
        + x[41])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
