"""hs029

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 29 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 1 equation, 1 slack
Model:        3 variables, 1 constraint (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; quadratic constraints
Reference:    -22.6274173474, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs029.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(3)]
    m.Equation(x[0]**2 + 2*x[1]**2 + 4*x[2]**2 <= 48)
    m.Minimize(-(x[0]*x[1]*x[2]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
