"""hs042

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 42 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 2 equations, 0 slacks
Model:        4 variables, 2 constraints (2 equalities), 1 linear or quadratic nonzero
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    13.8578640763, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs042.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1, lb=0) for _ in range(4)]
    m.Equation(x[0]**2 + x[1]**2 == 2)
    m.Equation(x[2] == 2)
    m.Minimize((x[2] - 1)**2 + (x[3] - 2)**2 + (x[0] - 3)**2 + (x[1] - 4)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
