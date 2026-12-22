"""hs011

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 11 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 1 equation, 1 slack
Model:        2 variables, 1 constraint (0 equalities), 1 linear or quadratic nonzero
Features:     convex; inequality constraints only; quadratic constraints
Reference:    -8.49846426363, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs011.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(4.9))
    x.append(m.Var(0.1))
    m.Equation(x[0]**2 - x[1] <= 0)
    m.Minimize((x[0] - 5)**2 + x[1]**2 - 25)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
