"""hs039

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 39 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 2 equations, 0 slacks
Model:        4 variables, 2 constraints (2 equalities), 3 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; quadratic constraints; nonlinear
              constraints
Reference:    -1.00000000005, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs039.nl
Also in:      N2/bt9
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(2) for _ in range(4)]
    m.Equation(x[3] - x[1]**2 - x[0]**3 == 0)
    m.Equation(x[0]**2 - x[3] - x[2]**2 == 0)
    m.Minimize(-x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
