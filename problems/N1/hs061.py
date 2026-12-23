"""hs061

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 61 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 2 equations, 0 slacks
Model:        3 variables, 2 constraints (2 equalities), 5 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    -143.646142208, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs061.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(3)]
    m.Equation(3*x[2] - 2*x[0]**2 == 7)
    m.Equation(4*x[2] - x[1]**2 == 11)
    m.Minimize(16*x[0] - 24*x[1] - 33*x[2] + 4*x[2]**2 + 2*x[0]**2 + 2*x[1]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
