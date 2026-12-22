"""hs106

Set:          N1, Hock-Schittkowski
Application:  heat exchanger design problem
Type:         NLP, minimize
Solver size:  22 variables (0 integer), 14 equations, 6 slacks
Model:        8 variables, 14 constraints (8 equalities), 23 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; two-sided rows; wide coefficient range (1e+06)
Reference:    7049.24795295, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs106.nl
Also in:      N5/hs106
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(5000) for _ in range(3)]
    x.append(m.Var(200))
    x.append(m.Var(350))
    x.append(m.Var(150))
    x.append(m.Var(225))
    x.append(m.Var(425))
    m.Equation(x[0]*x[5] - 100*x[0] - 833.3325*x[3] >= -83333.33)
    m.Equation(1250*x[3] - 1250*x[4] + x[1]*x[6] - x[1]*x[3] >= 0)
    m.Equation(2500*x[4] + x[2]*x[7] - x[2]*x[4] >= 1250000)
    m.Equation(-(0.0025*x[3]) - 0.0025*x[5] >= -1)
    m.Equation(0.0025*x[3] - 0.0025*x[4] - 0.0025*x[6] >= -1)
    m.Equation(0.01*x[4] - 0.01*x[7] >= -1)
    r0 = m.Var(100, lb=100, ub=10000)
    m.Equation(r0 == x[0])
    r1 = m.Var(1000, lb=1000, ub=10000)
    m.Equation(r1 == x[1])
    r2 = m.Var(1000, lb=1000, ub=10000)
    m.Equation(r2 == x[2])
    r3 = m.Var(10, lb=10, ub=1000)
    m.Equation(r3 == x[3])
    r4 = m.Var(10, lb=10, ub=1000)
    m.Equation(r4 == x[4])
    r5 = m.Var(10, lb=10, ub=1000)
    m.Equation(r5 == x[5])
    r6 = m.Var(10, lb=10, ub=1000)
    m.Equation(r6 == x[6])
    r7 = m.Var(10, lb=10, ub=1000)
    m.Equation(r7 == x[7])
    m.Minimize(x[0] + x[1] + x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
