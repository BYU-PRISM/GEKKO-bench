"""hs071

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 71 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 2 equations, 1 slack
Model:        4 variables, 2 constraints (1 equalities), 1 linear or quadratic nonzero
Features:     convexity not established; quadratic constraints; nonlinear constraints
Reference:    17.0140168777, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs071.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1, lb=1, ub=5))
    x += [m.Var(5, lb=1, ub=5) for _ in range(2)]
    x.append(m.Var(1, lb=1, ub=5))
    m.Equation(x[0]*x[1]*x[2]*x[3] >= 25)
    m.Equation(x[0]**2 + x[1]**2 + x[2]**2 + x[3]**2 == 40)
    m.Minimize(x[2] + x[0]*x[3]*(x[0] + x[1] + x[2]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
