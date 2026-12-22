"""tltr

Set:          X2, MINLPLib
Application:  Trim loss minimization problem
Type:         MINLP, minimize
Solver size:  102 variables (48 integer), 54 equations, 54 slacks
Model:        48 variables, 54 constraints (0 equalities), 173 linear or quadratic nonzeros
Features:     nonconvex; pure binary and integer; inequality constraints only; quadratic constraints
Reference:    48.06666667, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       tltr.nl
Also in:      M5/tltr-nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(1, lb=0, ub=5, integer=integer))
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(8)]
    x.append(m.Var(1, lb=0, ub=5, integer=integer))
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(9)]
    x.append(m.Var(1, lb=0, ub=5, integer=integer))
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(7)]
    x.append(m.Var(15, lb=0, ub=100, integer=integer))
    x.append(m.Var(80, lb=0, ub=100, integer=integer))
    x += [m.Var(0, lb=0, ub=100, integer=integer) for _ in range(7)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    m.Equation(x[27]*x[0] + x[30]*x[3] + x[33]*x[6] + x[28]*x[1] + x[31]*x[4] + x[34]*x[7] + x[29]*x[2] + x[32]*x[5]
        + x[35]*x[8] >= 9)
    m.Equation(x[27]*x[9] + x[30]*x[12] + x[33]*x[15] + x[28]*x[10] + x[31]*x[13] + x[34]*x[16] + x[29]*x[11]
        + x[32]*x[14] + x[35]*x[17] >= 15)
    m.Equation(x[27]*x[18] + x[30]*x[21] + x[33]*x[24] + x[28]*x[19] + x[31]*x[22] + x[34]*x[25] + x[29]*x[20]
        + x[32]*x[23] + x[35]*x[26] >= 80)
    m.Equation(12*x[0] + 24*x[9] + 36*x[18] - 48*x[39] <= 0)
    m.Equation(12*x[1] + 24*x[10] + 36*x[19] - 48*x[40] <= 0)
    m.Equation(12*x[2] + 24*x[11] + 36*x[20] - 62*x[41] <= 0)
    m.Equation(12*x[3] + 24*x[12] + 36*x[21] - 48*x[42] <= 0)
    m.Equation(12*x[4] + 24*x[13] + 36*x[22] - 48*x[43] <= 0)
    m.Equation(12*x[5] + 24*x[14] + 36*x[23] - 62*x[44] <= 0)
    m.Equation(12*x[6] + 24*x[15] + 36*x[24] - 48*x[45] <= 0)
    m.Equation(12*x[7] + 24*x[16] + 36*x[25] - 48*x[46] <= 0)
    m.Equation(12*x[8] + 24*x[17] + 36*x[26] - 62*x[47] <= 0)
    m.Equation(x[39] - x[0] - x[9] - x[18] <= 0)
    m.Equation(x[40] - x[1] - x[10] - x[19] <= 0)
    m.Equation(x[41] - x[2] - x[11] - x[20] <= 0)
    m.Equation(x[42] - x[3] - x[12] - x[21] <= 0)
    m.Equation(x[43] - x[4] - x[13] - x[22] <= 0)
    m.Equation(x[44] - x[5] - x[14] - x[23] <= 0)
    m.Equation(x[45] - x[6] - x[15] - x[24] <= 0)
    m.Equation(x[46] - x[7] - x[16] - x[25] <= 0)
    m.Equation(x[47] - x[8] - x[17] - x[26] <= 0)
    m.Equation(x[27] - 72*x[39] <= 0)
    m.Equation(x[28] - 182*x[40] <= 0)
    m.Equation(x[29] - 182*x[41] <= 0)
    m.Equation(x[30] - 72*x[42] <= 0)
    m.Equation(x[31] - 182*x[43] <= 0)
    m.Equation(x[32] - 182*x[44] <= 0)
    m.Equation(x[33] - 72*x[45] <= 0)
    m.Equation(x[34] - 182*x[46] <= 0)
    m.Equation(x[35] - 182*x[47] <= 0)
    m.Equation(x[0] + x[9] + x[18] - 5*x[39] <= 0)
    m.Equation(x[1] + x[10] + x[19] - 5*x[40] <= 0)
    m.Equation(x[2] + x[11] + x[20] - 5*x[41] <= 0)
    m.Equation(x[3] + x[12] + x[21] - 5*x[42] <= 0)
    m.Equation(x[4] + x[13] + x[22] - 5*x[43] <= 0)
    m.Equation(x[5] + x[14] + x[23] - 5*x[44] <= 0)
    m.Equation(x[6] + x[15] + x[24] - 5*x[45] <= 0)
    m.Equation(x[7] + x[16] + x[25] - 5*x[46] <= 0)
    m.Equation(x[8] + x[17] + x[26] - 5*x[47] <= 0)
    m.Equation(7*x[27] + 7*x[30] + 7*x[33] - 500*x[36] <= 0)
    m.Equation(7*x[28] + 7*x[31] + 7*x[34] - 1270*x[37] <= 0)
    m.Equation(7*x[29] + 7*x[32] + 7*x[35] - 1270*x[38] <= 0)
    m.Equation(x[42] - x[39] <= 0)
    m.Equation(x[43] - x[40] <= 0)
    m.Equation(x[44] - x[41] <= 0)
    m.Equation(x[45] - x[42] <= 0)
    m.Equation(x[46] - x[43] <= 0)
    m.Equation(x[47] - x[44] <= 0)
    m.Equation(x[30] - x[27] <= 0)
    m.Equation(x[31] - x[28] <= 0)
    m.Equation(x[32] - x[29] <= 0)
    m.Equation(x[33] - x[30] <= 0)
    m.Equation(x[34] - x[31] <= 0)
    m.Equation(x[35] - x[32] <= 0)
    m.Minimize(35*x[37] + 35*x[38] + 6.53333333333333*x[39] + 6.53333333333333*x[40] + 6.7375*x[41]
        + 6.53333333333333*x[42] + 6.53333333333333*x[43] + 6.7375*x[44] + 6.53333333333333*x[45]
        + 6.53333333333333*x[46] + 6.7375*x[47])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
