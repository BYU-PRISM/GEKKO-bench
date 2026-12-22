"""hs077

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 77 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 2 equations, 0 slacks
Model:        5 variables, 2 constraints (2 equalities), 1 linear or quadratic nonzero
Features:     convexity not established; equality constraints only; nonlinear constraints; functions:
              trigonometric
Reference:    0.241504901083, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs077.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(2) for _ in range(5)]
    m.Equation(x[0]**2*x[2] + m.sin(x[2] - x[3]) == 2.8284271247461903)
    m.Equation(x[4] + x[1]**4*x[2]**2 == 9.414213562373096)
    m.Minimize((x[0] - 1)**2 + (x[0] - x[4])**2 + (x[1] - 1)**2 + (x[2] - 1)**4 + (x[3] - 1)**6)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
