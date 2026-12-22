"""ex5_2_5

Set:          X2, MINLPLib
Application:  pooling and blending
Type:         NLP, minimize
Solver size:  48 variables (0 integer), 19 equations, 16 slacks
Model:        32 variables, 19 constraints (3 equalities), 43 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -3500.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex5_2_5.nl
Also in:      N5/ex5_2_5
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1) for _ in range(12)]
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(3)]
    m.Equation(x[6]*x[12] + x[6]*x[13] + x[6]*x[14] + x[6]*x[15] + x[6]*x[16] + x[7]*x[17] + x[7]*x[18] + x[7]*x[19]
        + x[7]*x[20] + x[7]*x[21] + x[8]*x[22] + x[8]*x[23] + x[8]*x[24] + x[8]*x[25] + x[8]*x[26] <= 50)
    m.Equation((3*x[0] + x[3] + x[6] + 1.5*x[9] - 2.5)*x[12] - 0.5*x[27]
        + (3*x[1] + x[4] + x[7] + 1.5*x[10] - 2.5)*x[17] + (3*x[2] + x[5] + x[8] + 1.5*x[11] - 2.5)*x[22] <= 0)
    m.Equation(0.5*x[27] + (x[0] + 3*x[3] + 2.5*x[6] + 2.5*x[9] - 2)*x[12]
        + (x[1] + 3*x[4] + 2.5*x[7] + 2.5*x[10] - 2)*x[17]
        + (x[2] + 3*x[5] + 2.5*x[8] + 2.5*x[11] - 2)*x[22] <= 0)
    m.Equation(0.5*x[28] + (3*x[0] + x[3] + x[6] + 1.5*x[9] - 1.5)*x[13]
        + (3*x[1] + x[4] + x[7] + 1.5*x[10] - 1.5)*x[18] + (3*x[2] + x[5] + x[8] + 1.5*x[11] - 1.5)*x[23] <= 0)
    m.Equation((x[0] + 3*x[3] + 2.5*x[6] + 2.5*x[9] - 2.5)*x[13] + (x[1] + 3*x[4] + 2.5*x[7] + 2.5*x[10] - 2.5)*x[18]
        + (x[2] + 3*x[5] + 2.5*x[8] + 2.5*x[11] - 2.5)*x[23] <= 0)
    m.Equation((3*x[0] + x[3] + x[6] + 1.5*x[9] - 2)*x[14] + (3*x[1] + x[4] + x[7] + 1.5*x[10] - 2)*x[19]
        + (3*x[2] + x[5] + x[8] + 1.5*x[11] - 2)*x[24] <= 0)
    m.Equation((x[0] + 3*x[3] + 2.5*x[6] + 2.5*x[9] - 2.6)*x[14] - 0.1*x[29]
        + (x[1] + 3*x[4] + 2.5*x[7] + 2.5*x[10] - 2.6)*x[19]
        + (x[2] + 3*x[5] + 2.5*x[8] + 2.5*x[11] - 2.6)*x[24] <= 0)
    m.Equation((3*x[0] + x[3] + x[6] + 1.5*x[9] - 2)*x[15] + (3*x[1] + x[4] + x[7] + 1.5*x[10] - 2)*x[20]
        + (3*x[2] + x[5] + x[8] + 1.5*x[11] - 2)*x[25] <= 0)
    m.Equation(0.5*x[30] + (x[0] + 3*x[3] + 2.5*x[6] + 2.5*x[9] - 2)*x[15]
        + (x[1] + 3*x[4] + 2.5*x[7] + 2.5*x[10] - 2)*x[20]
        + (x[2] + 3*x[5] + 2.5*x[8] + 2.5*x[11] - 2)*x[25] <= 0)
    m.Equation((3*x[0] + x[3] + x[6] + 1.5*x[9] - 2)*x[16] + (3*x[1] + x[4] + x[7] + 1.5*x[10] - 2)*x[21]
        + (3*x[2] + x[5] + x[8] + 1.5*x[11] - 2)*x[26] <= 0)
    m.Equation(0.5*x[31] + (x[0] + 3*x[3] + 2.5*x[6] + 2.5*x[9] - 2)*x[16]
        + (x[1] + 3*x[4] + 2.5*x[7] + 2.5*x[10] - 2)*x[21]
        + (x[2] + 3*x[5] + 2.5*x[8] + 2.5*x[11] - 2)*x[26] <= 0)
    m.Equation(x[12] + x[17] + x[22] + x[27] <= 100)
    m.Equation(x[13] + x[18] + x[23] + x[28] <= 200)
    m.Equation(x[14] + x[19] + x[24] + x[29] <= 100)
    m.Equation(x[15] + x[20] + x[25] + x[30] <= 100)
    m.Equation(x[16] + x[21] + x[26] + x[31] <= 100)
    m.Equation(x[0] + x[3] + x[6] + x[9] == 1)
    m.Equation(x[1] + x[4] + x[7] + x[10] == 1)
    m.Equation(x[2] + x[5] + x[8] + x[11] == 1)
    m.Minimize(-(8*x[27]) - 5*x[28] - 9*x[29] - 6*x[30] - 4*x[31] - (18 - 6*x[0] - 16*x[3] - 15*x[6] - 12*x[9])*x[12]
        - (18 - 6*x[1] - 16*x[4] - 15*x[7] - 12*x[10])*x[17]
        - (18 - 6*x[2] - 16*x[5] - 15*x[8] - 12*x[11])*x[22]
        - (15 - 6*x[0] - 16*x[3] - 15*x[6] - 12*x[9])*x[13]
        - (15 - 6*x[1] - 16*x[4] - 15*x[7] - 12*x[10])*x[18]
        - (15 - 6*x[2] - 16*x[5] - 15*x[8] - 12*x[11])*x[23]
        - (19 - 6*x[0] - 16*x[3] - 15*x[6] - 12*x[9])*x[14]
        - (19 - 6*x[1] - 16*x[4] - 15*x[7] - 12*x[10])*x[19]
        - (19 - 6*x[2] - 16*x[5] - 15*x[8] - 12*x[11])*x[24]
        - (16 - 6*x[0] - 16*x[3] - 15*x[6] - 12*x[9])*x[15]
        - (16 - 6*x[1] - 16*x[4] - 15*x[7] - 12*x[10])*x[20]
        - (16 - 6*x[2] - 16*x[5] - 15*x[8] - 12*x[11])*x[25]
        - (14 - 6*x[0] - 16*x[3] - 15*x[6] - 12*x[9])*x[16]
        - (14 - 6*x[1] - 16*x[4] - 15*x[7] - 12*x[10])*x[21]
        - (14 - 6*x[2] - 16*x[5] - 15*x[8] - 12*x[11])*x[26])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
