"""tls2

Set:          X2, MINLPLib
Application:  Trim loss minimization problem
Type:         MINLP, minimize
Solver size:  55 variables (33 integer), 24 equations, 18 slacks
Model:        37 variables, 24 constraints (6 equalities), 201 linear or quadratic nonzeros
Features:     convex; mixed binary and integer; nonlinear constraints; functions: sqrt
Reference:    5.3, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       tls2.nl
Also in:      X3/tls2
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=1) for _ in range(4)]
    x += [m.Var(1, lb=1, ub=100, integer=integer) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(31)]
    m.Equation(x[8] + 2*x[9] + 3*x[10] + 4*x[11] + 5*x[12] + 6*x[13] + 7*x[14] + 8*x[15] + x[16] + 2*x[17] + 3*x[18]
        + 4*x[19] + 5*x[20] + 6*x[21] + 7*x[22] + x[23] + 2*x[24] + 3*x[25] + 4*x[26] + x[27] + 2*x[28]
        + 3*x[29] + 4*x[30] - m.sqrt(x[4]*x[0]) - m.sqrt(x[5]*x[1]) <= -10)
    m.Equation(x[8] + 2*x[9] + 3*x[10] + 4*x[11] + 5*x[12] + 6*x[13] + 7*x[14] + 8*x[15] + x[16] + 2*x[17] + 3*x[18]
        + 4*x[19] + 5*x[20] + 6*x[21] + 7*x[22] + x[31] + 2*x[32] + 3*x[33] + x[34] + 2*x[35] + 3*x[36]
        - m.sqrt(x[4]*x[2]) - m.sqrt(x[5]*x[3]) <= -9)
    m.Equation(460*x[23] + 920*x[24] + 1380*x[25] + 1840*x[26] + 570*x[31] + 1140*x[32] + 1710*x[33] <= 1900)
    m.Equation(460*x[27] + 920*x[28] + 1380*x[29] + 1840*x[30] + 570*x[34] + 1140*x[35] + 1710*x[36] <= 1900)
    m.Equation(-(460*x[23]) - 920*x[24] - 1380*x[25] - 1840*x[26] - 570*x[31] - 1140*x[32] - 1710*x[33] <= -1700)
    m.Equation(-(460*x[27]) - 920*x[28] - 1380*x[29] - 1840*x[30] - 570*x[34] - 1140*x[35] - 1710*x[36] <= -1700)
    m.Equation(x[23] + 2*x[24] + 3*x[25] + 4*x[26] + x[31] + 2*x[32] + 3*x[33] <= 5)
    m.Equation(x[27] + 2*x[28] + 3*x[29] + 4*x[30] + x[34] + 2*x[35] + 3*x[36] <= 5)
    m.Equation(x[6] - x[8] - 2*x[9] - 3*x[10] - 4*x[11] - 5*x[12] - 6*x[13] - 7*x[14] - 8*x[15] <= 0)
    m.Equation(x[7] - x[16] - 2*x[17] - 3*x[18] - 4*x[19] - 5*x[20] - 6*x[21] - 7*x[22] <= 0)
    m.Equation(x[8] - 8*x[6] + 2*x[9] + 3*x[10] + 4*x[11] + 5*x[12] + 6*x[13] + 7*x[14] + 8*x[15] <= 0)
    m.Equation(x[16] - 7*x[7] + 2*x[17] + 3*x[18] + 4*x[19] + 5*x[20] + 6*x[21] + 7*x[22] <= 0)
    m.Equation(x[4] - 3*x[8] - 8*x[9] - 15*x[10] - 24*x[11] - 35*x[12] - 48*x[13] - 63*x[14] - 80*x[15] == 1)
    m.Equation(x[5] - 3*x[16] - 8*x[17] - 15*x[18] - 24*x[19] - 35*x[20] - 48*x[21] - 63*x[22] == 1)
    m.Equation(x[8] + x[9] + x[10] + x[11] + x[12] + x[13] + x[14] + x[15] <= 1)
    m.Equation(x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] <= 1)
    m.Equation(x[0] - 3*x[23] - 8*x[24] - 15*x[25] - 24*x[26] == 1)
    m.Equation(x[1] - 3*x[27] - 8*x[28] - 15*x[29] - 24*x[30] == 1)
    m.Equation(x[2] - 3*x[31] - 8*x[32] - 15*x[33] == 1)
    m.Equation(x[3] - 3*x[34] - 8*x[35] - 15*x[36] == 1)
    m.Equation(x[23] + x[24] + x[25] + x[26] <= 1)
    m.Equation(x[27] + x[28] + x[29] + x[30] <= 1)
    m.Equation(x[31] + x[32] + x[33] <= 1)
    m.Equation(x[34] + x[35] + x[36] <= 1)
    m.Minimize(0.1*x[6] + 0.2*x[7] + x[8] + 2*x[9] + 3*x[10] + 4*x[11] + 5*x[12] + 6*x[13] + 7*x[14] + 8*x[15] + x[16]
        + 2*x[17] + 3*x[18] + 4*x[19] + 5*x[20] + 6*x[21] + 7*x[22])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
