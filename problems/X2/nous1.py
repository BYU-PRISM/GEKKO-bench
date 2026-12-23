"""nous1

Set:          X2, MINLPLib
Application:  Synthesis of General Distillation Sequences
Type:         MINLP, minimize
Solver size:  52 variables (2 integer), 43 equations, 2 slacks
Model:        50 variables, 43 constraints (41 equalities), 74 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    1.567072, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       nous1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(57.1428571428572, lb=0, ub=300))
    x.append(m.Var(85.7142857142855, lb=0, ub=300))
    x.append(m.Var(0.5, lb=0, ub=1))
    x.append(m.Var(0.425, lb=0, ub=1))
    x += [m.Var(0.333333333333333, lb=0, ub=1) for _ in range(2)]
    x.append(m.Var(0.85, lb=0.85, ub=1))
    x.append(m.Var(1, lb=0.85, ub=1))
    x += [m.Var(0.85, lb=0.85, ub=1) for _ in range(2)]
    x.append(m.Var(24.2857142857143, lb=0, ub=300))
    x.append(m.Var(32.8571428571428, lb=0, ub=300))
    x.append(m.Var(57.142857142857, lb=0, ub=300))
    x.append(m.Var(28.5714285714285, lb=0, ub=300))
    x.append(m.Var(57.1428571428572, lb=0, ub=300))
    x += [m.Var(0, lb=0, ub=300) for _ in range(2)]
    x.append(m.Var(24.2857142857143, lb=0, ub=300))
    x.append(m.Var(32.8571428571428, lb=0, ub=300))
    x += [m.Var(0, lb=0, ub=300) for _ in range(4)]
    x.append(m.Var(28.5714285714285, lb=0, ub=300))
    x.append(m.Var(28.5714285714286, lb=0, ub=100))
    x.append(m.Var(24.2857142857143, lb=0, ub=100))
    x += [m.Var(28.5714285714285, lb=0, ub=100) for _ in range(2)]
    x.append(m.Var(0.075, lb=0, ub=1))
    x.append(m.Var(0.333333333333333, lb=0, ub=1))
    x.append(m.Var(1, lb=0, ub=1))
    x += [m.Var(0, lb=0, ub=1) for _ in range(2)]
    x.append(m.Var(0.130434782608696, lb=0, ub=1))
    x.append(m.Var(0.739130434782609, lb=0, ub=1))
    x.append(m.Var(0.130434782608694, lb=0, ub=1))
    x.append(m.Var(0.5, lb=0, ub=1))
    x.append(m.Var(0.425, lb=0, ub=1))
    x.append(m.Var(0.075, lb=0, ub=1))
    x.append(m.Var(0, lb=0, ub=1))
    x.append(m.Var(0.150000000000001, lb=0, ub=1))
    x.append(m.Var(0.85, lb=0, ub=1))
    x.append(m.Var(0, lb=0, ub=300))
    x.append(m.Var(85.7142857142855, lb=0, ub=300))
    x.append(m.Var(77.1428571428574, lb=0))
    x.append(m.Var(137.142857142857, lb=0))
    x.append(m.Var(4.28571428571429, lb=0, ub=100))
    x.append(m.Var(28.5714285714285, lb=0, ub=100))
    x.append(m.Var(0.190476190476191, lb=0, ub=1, integer=integer))
    x.append(m.Var(0.285714285714285, lb=0, ub=1, integer=integer))
    m.Equation(x[24] - 0.333333333333333*x[42] - x[14]*x[36] == 0)
    m.Equation(x[25] - 0.333333333333333*x[42] - x[14]*x[37] == 0)
    m.Equation(x[46] - 0.333333333333333*x[42] - x[14]*x[38] == 0)
    m.Equation(x[47] - 0.333333333333333*x[43] - x[15]*x[33] == 0)
    m.Equation(x[26] - 0.333333333333333*x[43] - x[15]*x[34] == 0)
    m.Equation(x[27] - 0.333333333333333*x[43] - x[15]*x[35] == 0)
    m.Equation(x[24] - x[10]*x[30] - x[11]*x[33] == 0)
    m.Equation(x[25] - x[10]*x[31] - x[11]*x[34] == 0)
    m.Equation(x[46] - x[10]*x[32] - x[11]*x[35] == 0)
    m.Equation(x[47] - x[12]*x[36] - x[13]*x[39] == 0)
    m.Equation(x[26] - x[12]*x[37] - x[13]*x[40] == 0)
    m.Equation(x[27] - x[12]*x[38] - x[13]*x[41] == 0)
    m.Equation(x[24]*x[6] - x[10]*x[30] == 0)
    m.Equation(x[25]*x[7] - x[11]*x[34] == 0)
    m.Equation(x[26]*x[8] - x[12]*x[37] == 0)
    m.Equation(x[27]*x[9] - x[13]*x[41] == 0)
    m.Equation(0.333333333333333*x[44] + x[16]*x[30] + x[18]*x[33] + x[20]*x[36] + x[22]*x[39] == 30)
    m.Equation(0.333333333333333*x[44] + x[16]*x[31] + x[18]*x[34] + x[20]*x[37] + x[22]*x[40] == 50)
    m.Equation(0.333333333333333*x[44] + x[16]*x[32] + x[18]*x[35] + x[20]*x[38] + x[22]*x[41] == 30)
    m.Equation(0.333333333333333*x[45] + x[17]*x[30] + x[19]*x[33] + x[21]*x[36] + x[23]*x[39] == 70)
    m.Equation(0.333333333333333*x[45] + x[17]*x[31] + x[19]*x[34] + x[21]*x[37] + x[23]*x[40] == 50)
    m.Equation(0.333333333333333*x[45] + x[17]*x[32] + x[19]*x[35] + x[21]*x[38] + x[23]*x[41] == 70)
    m.Equation(x[0]*x[2] - x[24] == 0)
    m.Equation(x[0]*x[3] - x[25] == 0)
    m.Equation(x[0]*x[28] - x[46] == 0)
    m.Equation(x[1]*x[4] - x[47] == 0)
    m.Equation(x[1]*x[5] - x[26] == 0)
    m.Equation(x[1]*x[29] - x[27] == 0)
    m.Equation(x[42] + x[43] + x[44] + x[45] == 300)
    m.Equation(x[10] - x[16] - x[17] == 0)
    m.Equation(x[11] - x[15] - x[18] - x[19] == 0)
    m.Equation(x[12] - x[14] - x[20] - x[21] == 0)
    m.Equation(x[13] - x[22] - x[23] == 0)
    m.Equation(x[30] + x[31] + x[32] == 1)
    m.Equation(x[33] + x[34] + x[35] == 1)
    m.Equation(x[36] + x[37] + x[38] == 1)
    m.Equation(x[39] + x[40] + x[41] == 1)
    m.Equation(x[2] + x[3] + x[28] == 1)
    m.Equation(x[4] + x[5] + x[29] == 1)
    m.Equation(x[32] == 0)
    m.Equation(x[39] == 0)
    m.Equation(x[0] - 300*x[48] <= 0)
    m.Equation(x[1] - 300*x[49] <= 0)
    m.Minimize(0.23947*x[48] + 0.75835*x[49]
        + (0.0042656*x[3] - 0.0005719*x[2] + 0.0093514*x[6] + 0.0077308*x[7] - 0.0139904)*x[0]
        + (0.0016371*x[4] + 0.0288996*x[5] + 0.0338147*x[8] + 0.0373349*x[9] - 0.0661588)*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
