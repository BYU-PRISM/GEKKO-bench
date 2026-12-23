"""hs037

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 37 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 2 equations, 2 slacks
Model:        3 variables, 2 constraints (0 equalities), 6 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only
Reference:    -3456.00010369, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs037.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(10, lb=0, ub=42) for _ in range(3)]
    m.Equation(x[0] + 2*x[1] + 2*x[2] <= 72)
    m.Equation(x[0] + 2*x[1] + 2*x[2] >= 0)
    m.Minimize(-(x[0]*x[1]*x[2]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
