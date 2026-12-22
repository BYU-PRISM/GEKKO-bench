"""p2gon

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  largest small polygon
Type:         NLP, maximize
Solver size:  26 variables (0 integer), 18 equations, 8 slacks
Model:        18 variables, 18 constraints (10 equalities), 17 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    0.77685876654, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       p2gon.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.5, lb=0, ub=1) for _ in range(9)]
    x.append(m.Var(0.1111111111111111, lb=0, ub=1))
    x.append(m.Var(0.2222222222222222, lb=0, ub=1))
    x.append(m.Var(0.3333333333333333, lb=0, ub=1))
    x.append(m.Var(0.4444444444444444, lb=0, ub=1))
    x.append(m.Var(0.5555555555555556, lb=0, ub=1))
    x.append(m.Var(0.6666666666666666, lb=0, ub=1))
    x.append(m.Var(0.7777777777777778, lb=0, ub=1))
    x.append(m.Var(0.8888888888888888, lb=0, ub=1))
    x.append(m.Var(1, lb=0, ub=1))
    m.Equation((x[4] + x[3])**2 + (x[13] - x[12])**2 == 1)
    m.Equation((x[4] + x[4])**2 + (x[13] - x[13])**2 == 1)
    m.Equation((x[5] + x[2])**2 + (x[14] - x[11])**2 == 1)
    m.Equation((x[5] + x[3])**2 + (x[14] - x[12])**2 == 1)
    m.Equation((x[6] + x[1])**2 + (x[15] - x[10])**2 == 1)
    m.Equation((x[6] + x[2])**2 + (x[15] - x[11])**2 == 1)
    m.Equation((x[7] + x[0])**2 + (x[16] - x[9])**2 == 1)
    m.Equation((x[7] + x[1])**2 + (x[16] - x[10])**2 == 1)
    m.Equation((x[8] + x[0])**2 + (x[17] - x[9])**2 == 1)
    m.Equation(x[8]**2 + x[17]**2 == 1)
    m.Equation(x[10] - x[9] >= 0)
    m.Equation(x[11] - x[10] >= 0)
    m.Equation(x[12] - x[11] >= 0)
    m.Equation(x[13] - x[12] >= 0)
    m.Equation(x[14] - x[13] >= 0)
    m.Equation(x[15] - x[14] >= 0)
    m.Equation(x[16] - x[15] >= 0)
    m.Equation(x[17] - x[16] >= 0)
    m.Maximize(x[8] + x[10]*(x[0] - x[2]) + x[11]*(x[1] - x[3]) + x[12]*(x[2] - x[4]) + x[13]*(x[3] - x[5])
        + x[14]*(x[4] - x[6]) + x[15]*(x[5] - x[7]) + x[16]*(x[6] - x[8]) + x[17]*x[7] - x[1]*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
