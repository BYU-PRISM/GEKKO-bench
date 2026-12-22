"""hs114

Set:          N1, Hock-Schittkowski
Application:  alkylation process problem
Type:         NLP, minimize
Solver size:  18 variables (0 integer), 11 equations, 8 slacks
Model:        10 variables, 11 constraints (3 equalities), 27 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; nonlinear constraints; functions: division
Reference:    -1768.80748266, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       hs114.nl
Also in:      N5/hs114
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(3048, lb=1e-05, ub=5000))
    x.append(m.Var(1745, lb=1e-05, ub=2000))
    x.append(m.Var(12000, lb=1e-05, ub=16000))
    x.append(m.Var(110, lb=1e-05, ub=120))
    x.append(m.Var(1974, lb=1e-05, ub=2000))
    x.append(m.Var(8, lb=3, ub=12))
    x.append(m.Var(3.6, lb=1.2, ub=4))
    x.append(m.Var(92.8, lb=90, ub=95))
    x.append(m.Var(89.2, lb=85, ub=93))
    x.append(m.Var(145, lb=145, ub=162))
    d0 = m.Intermediate(0.13167*(x[1]*x[5]) - 0.00667*(x[1]*x[5]**2))
    d1 = m.Intermediate(-(0.038*x[5]**2))
    m.Equation(1.12*x[1] - 0.99*x[0] + d0 >= 0)
    m.Equation(1.098*x[5] - 0.99*x[7] + 0.325*x[8] + d1 >= -57.425)
    m.Equation(1.0101010101010102*x[0] - 1.12*x[1] - d0 >= 0)
    m.Equation(1.0101010101010102*x[7] - 1.098*x[5] - 0.325*x[8] - d1 >= 57.425)
    m.Equation(98000*x[3]/(x[0]*x[6] + 1000*x[3]) - x[8] == 0)
    m.Equation((x[2] + x[4])/x[1] - x[5] == 0)
    m.Equation(-(0.9*x[6]) - 0.222*x[9] >= -35.82)
    m.Equation(3*x[7] - 0.99*x[9] >= 133)
    m.Equation(1.1111111111111112*x[6] + 0.222*x[9] >= 35.82)
    m.Equation(1.0101010101010102*x[9] - 3*x[7] >= -133)
    m.Equation(1.22*x[0] - x[1] - x[4] == 0)
    m.Minimize(5.04*x[1] + 0.035*x[2] + 10*x[3] + 3.36*x[4] - 0.063*(x[0]*x[7]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
