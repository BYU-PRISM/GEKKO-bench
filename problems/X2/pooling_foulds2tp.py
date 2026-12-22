"""pooling_foulds2tp

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         NLP, minimize
Solver size:  52 variables (0 integer), 34 equations, 16 slacks
Model:        36 variables, 34 constraints (18 equalities), 131 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -1100.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       pooling_foulds2tp.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1) for _ in range(8)]
    x += [m.Var(0, lb=0, ub=600) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    m.Equation(x[12] - x[0]*x[8] == 0)
    m.Equation(x[13] - x[1]*x[8] == 0)
    m.Equation(x[14] - x[2]*x[8] == 0)
    m.Equation(x[15] - x[3]*x[8] == 0)
    m.Equation(x[16] - x[0]*x[9] == 0)
    m.Equation(x[17] - x[1]*x[9] == 0)
    m.Equation(x[18] - x[2]*x[9] == 0)
    m.Equation(x[19] - x[3]*x[9] == 0)
    m.Equation(x[20] - x[4]*x[10] == 0)
    m.Equation(x[21] - x[5]*x[10] == 0)
    m.Equation(x[22] - x[6]*x[10] == 0)
    m.Equation(x[23] - x[7]*x[10] == 0)
    m.Equation(x[24] - x[4]*x[11] == 0)
    m.Equation(x[25] - x[5]*x[11] == 0)
    m.Equation(x[26] - x[6]*x[11] == 0)
    m.Equation(x[27] - x[7]*x[11] == 0)
    m.Equation(x[12] + x[13] + x[14] + x[15] <= 600)
    m.Equation(x[16] + x[17] + x[18] + x[19] <= 600)
    m.Equation(x[28] + x[29] + x[30] + x[31] <= 600)
    m.Equation(x[20] + x[21] + x[22] + x[23] <= 600)
    m.Equation(x[24] + x[25] + x[26] + x[27] <= 600)
    m.Equation(x[32] + x[33] + x[34] + x[35] <= 600)
    m.Equation(x[12] + x[13] + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] <= 600)
    m.Equation(x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] <= 600)
    m.Equation(x[12] + x[16] + x[20] + x[24] + x[28] + x[32] <= 100)
    m.Equation(x[13] + x[17] + x[21] + x[25] + x[29] + x[33] <= 200)
    m.Equation(x[14] + x[18] + x[22] + x[26] + x[30] + x[34] <= 100)
    m.Equation(x[15] + x[19] + x[23] + x[27] + x[31] + x[35] <= 200)
    m.Equation(0.5*x[12] - 1.5*x[16] + x[20] - x[24] - 0.5*x[28] <= 0)
    m.Equation(1.5*x[13] - 0.5*x[17] + 2*x[21] + 0.5*x[29] + x[33] <= 0)
    m.Equation(0.5*x[22] - 2*x[18] - 1.5*x[26] - x[30] - 0.5*x[34] <= 0)
    m.Equation(x[15] - x[19] + 1.5*x[23] - 0.5*x[27] + 0.5*x[35] <= 0)
    m.Equation(x[0] + x[1] + x[2] + x[3] == 1)
    m.Equation(x[4] + x[5] + x[6] + x[7] == 1)
    m.Minimize(7*x[16] - 3*x[12] - 9*x[13] - 6*x[15] + x[17] + 10*x[18] + 4*x[19] - 6*x[20] - 12*x[21] - 3*x[22]
        - 9*x[23] + 4*x[24] - 2*x[25] + 7*x[26] + x[27] + x[28] - 5*x[29] + 4*x[30] - 2*x[31] - 2*x[32]
        - 8*x[33] + x[34] - 5*x[35])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
