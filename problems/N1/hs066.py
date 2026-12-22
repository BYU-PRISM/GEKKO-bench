"""hs066

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 66 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  8 variables (0 integer), 5 equations, 2 slacks
Model:        3 variables, 5 constraints (3 equalities), 7 linear or quadratic nonzeros
Features:     convexity not established; nonlinear constraints; functions: exp; two-sided rows
Reference:    0.518163265545, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs066.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0))
    x.append(m.Var(1.05))
    x.append(m.Var(2.9))
    m.Equation(x[1] - m.exp(x[0]) >= 0)
    m.Equation(x[2] - m.exp(x[1]) >= 0)
    r0 = m.Var(0, lb=0, ub=100)
    m.Equation(r0 == x[0])
    r1 = m.Var(0, lb=0, ub=100)
    m.Equation(r1 == x[1])
    r2 = m.Var(0, lb=0, ub=10)
    m.Equation(r2 == x[2])
    m.Minimize(0.2*x[2] - 0.8*x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
