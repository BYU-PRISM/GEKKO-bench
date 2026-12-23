"""pooling_foulds2pq

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         NLP, minimize
Solver size:  52 variables (0 integer), 34 equations, 16 slacks
Model:        36 variables, 34 constraints (18 equalities), 127 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -1100.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       pooling_foulds2pq.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1) for _ in range(4)]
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
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    m.Equation(x[20] - x[0]*x[4] == 0)
    m.Equation(x[21] - x[0]*x[5] == 0)
    m.Equation(x[22] - x[0]*x[6] == 0)
    m.Equation(x[23] - x[0]*x[7] == 0)
    m.Equation(x[24] - x[1]*x[4] == 0)
    m.Equation(x[25] - x[1]*x[5] == 0)
    m.Equation(x[26] - x[1]*x[6] == 0)
    m.Equation(x[27] - x[1]*x[7] == 0)
    m.Equation(x[28] - x[2]*x[8] == 0)
    m.Equation(x[29] - x[2]*x[9] == 0)
    m.Equation(x[30] - x[2]*x[10] == 0)
    m.Equation(x[31] - x[2]*x[11] == 0)
    m.Equation(x[32] - x[3]*x[8] == 0)
    m.Equation(x[33] - x[3]*x[9] == 0)
    m.Equation(x[34] - x[3]*x[10] == 0)
    m.Equation(x[35] - x[3]*x[11] == 0)
    m.Equation(x[20] + x[21] + x[22] + x[23] <= 600)
    m.Equation(x[24] + x[25] + x[26] + x[27] <= 600)
    m.Equation(x[12] + x[13] + x[14] + x[15] <= 600)
    m.Equation(x[28] + x[29] + x[30] + x[31] <= 600)
    m.Equation(x[32] + x[33] + x[34] + x[35] <= 600)
    m.Equation(x[16] + x[17] + x[18] + x[19] <= 600)
    m.Equation(x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] <= 600)
    m.Equation(x[28] + x[29] + x[30] + x[31] + x[32] + x[33] + x[34] + x[35] <= 600)
    m.Equation(x[12] + x[16] + x[20] + x[24] + x[28] + x[32] <= 100)
    m.Equation(x[13] + x[17] + x[21] + x[25] + x[29] + x[33] <= 200)
    m.Equation(x[14] + x[18] + x[22] + x[26] + x[30] + x[34] <= 100)
    m.Equation(x[15] + x[19] + x[23] + x[27] + x[31] + x[35] <= 200)
    m.Equation(0.5*x[20] - 0.5*x[12] - 1.5*x[24] + x[28] - x[32] <= 0)
    m.Equation(0.5*x[13] + x[17] + 1.5*x[21] - 0.5*x[25] + 2*x[29] <= 0)
    m.Equation(0.5*x[30] - x[14] - 0.5*x[18] - 2*x[26] - 1.5*x[34] <= 0)
    m.Equation(0.5*x[19] + x[23] - x[27] + 1.5*x[31] - 0.5*x[35] <= 0)
    m.Equation(x[0] + x[1] == 1)
    m.Equation(x[2] + x[3] == 1)
    m.Minimize(x[12] - 5*x[13] + 4*x[14] - 2*x[15] - 2*x[16] - 8*x[17] + x[18] - 5*x[19] - 3*x[20] - 9*x[21] - 6*x[23]
        + 7*x[24] + x[25] + 10*x[26] + 4*x[27] - 6*x[28] - 12*x[29] - 3*x[30] - 9*x[31] + 4*x[32]
        - 2*x[33] + 7*x[34] + x[35])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
