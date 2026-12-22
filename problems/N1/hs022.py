"""hs022

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 22 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 2 equations, 2 slacks
Model:        2 variables, 2 constraints (0 equalities), 3 linear or quadratic nonzeros
Features:     convex; inequality constraints only; quadratic constraints
Reference:    0.99999993003, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs022.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(2) for _ in range(2)]
    m.Equation(x[1] - x[0]**2 >= 0)
    m.Equation(x[0] + x[1] <= 2)
    m.Minimize((x[0] - 2)**2 + (x[1] - 1)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
