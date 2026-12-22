"""pooling_foulds2stp

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         NLP, minimize
Solver size:  64 variables (0 integer), 52 equations, 16 slacks
Model:        48 variables, 52 constraints (36 equalities), 151 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -1100.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       pooling_foulds2stp.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=600) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=1) for _ in range(12)]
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
    m.Equation(x[32] - x[12]*x[4] == 0)
    m.Equation(x[33] - x[12]*x[5] == 0)
    m.Equation(x[34] - x[12]*x[6] == 0)
    m.Equation(x[35] - x[12]*x[7] == 0)
    m.Equation(x[36] - x[13]*x[4] == 0)
    m.Equation(x[37] - x[13]*x[5] == 0)
    m.Equation(x[38] - x[13]*x[6] == 0)
    m.Equation(x[39] - x[13]*x[7] == 0)
    m.Equation(x[40] - x[14]*x[8] == 0)
    m.Equation(x[41] - x[14]*x[9] == 0)
    m.Equation(x[42] - x[14]*x[10] == 0)
    m.Equation(x[43] - x[14]*x[11] == 0)
    m.Equation(x[44] - x[15]*x[8] == 0)
    m.Equation(x[45] - x[15]*x[9] == 0)
    m.Equation(x[46] - x[15]*x[10] == 0)
    m.Equation(x[47] - x[15]*x[11] == 0)
    m.Equation(x[32] - x[16]*x[0] == 0)
    m.Equation(x[33] - x[17]*x[0] == 0)
    m.Equation(x[34] - x[18]*x[0] == 0)
    m.Equation(x[35] - x[19]*x[0] == 0)
    m.Equation(x[36] - x[16]*x[1] == 0)
    m.Equation(x[37] - x[17]*x[1] == 0)
    m.Equation(x[38] - x[18]*x[1] == 0)
    m.Equation(x[39] - x[19]*x[1] == 0)
    m.Equation(x[40] - x[20]*x[2] == 0)
    m.Equation(x[41] - x[21]*x[2] == 0)
    m.Equation(x[42] - x[22]*x[2] == 0)
    m.Equation(x[43] - x[23]*x[2] == 0)
    m.Equation(x[44] - x[20]*x[3] == 0)
    m.Equation(x[45] - x[21]*x[3] == 0)
    m.Equation(x[46] - x[22]*x[3] == 0)
    m.Equation(x[47] - x[23]*x[3] == 0)
    m.Equation(x[32] + x[33] + x[34] + x[35] <= 600)
    m.Equation(x[36] + x[37] + x[38] + x[39] <= 600)
    m.Equation(x[24] + x[25] + x[26] + x[27] <= 600)
    m.Equation(x[40] + x[41] + x[42] + x[43] <= 600)
    m.Equation(x[44] + x[45] + x[46] + x[47] <= 600)
    m.Equation(x[28] + x[29] + x[30] + x[31] <= 600)
    m.Equation(x[32] + x[33] + x[34] + x[35] + x[36] + x[37] + x[38] + x[39] <= 600)
    m.Equation(x[40] + x[41] + x[42] + x[43] + x[44] + x[45] + x[46] + x[47] <= 600)
    m.Equation(x[24] + x[28] + x[32] + x[36] + x[40] + x[44] <= 100)
    m.Equation(x[25] + x[29] + x[33] + x[37] + x[41] + x[45] <= 200)
    m.Equation(x[26] + x[30] + x[34] + x[38] + x[42] + x[46] <= 100)
    m.Equation(x[27] + x[31] + x[35] + x[39] + x[43] + x[47] <= 200)
    m.Equation(0.5*x[32] - 0.5*x[24] - 1.5*x[36] + x[40] - x[44] <= 0)
    m.Equation(0.5*x[25] + x[29] + 1.5*x[33] - 0.5*x[37] + 2*x[41] <= 0)
    m.Equation(0.5*x[42] - x[26] - 0.5*x[30] - 2*x[38] - 1.5*x[46] <= 0)
    m.Equation(0.5*x[31] + x[35] - x[39] + 1.5*x[43] - 0.5*x[47] <= 0)
    m.Equation(x[12] + x[13] == 1)
    m.Equation(x[14] + x[15] == 1)
    m.Equation(x[16] + x[17] + x[18] + x[19] == 1)
    m.Equation(x[20] + x[21] + x[22] + x[23] == 1)
    m.Minimize(x[24] - 5*x[25] + 4*x[26] - 2*x[27] - 2*x[28] - 8*x[29] + x[30] - 5*x[31] - 3*x[32] - 9*x[33] - 6*x[35]
        + 7*x[36] + x[37] + 10*x[38] + 4*x[39] - 6*x[40] - 12*x[41] - 3*x[42] - 9*x[43] + 4*x[44]
        - 2*x[45] + 7*x[46] + x[47])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
