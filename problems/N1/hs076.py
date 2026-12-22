"""hs076

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 76 in Hock-Schittkowski
Type:         QP, minimize
Solver size:  7 variables (0 integer), 3 equations, 3 slacks
Model:        4 variables, 3 constraints (0 equalities), 14 linear or quadratic nonzeros
Features:     convex; inequality constraints only
Reference:    -4.68181823182, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs076.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.5, lb=0) for _ in range(4)]
    m.Equation(x[0] + 2*x[1] + x[2] + x[3] <= 5)
    m.Equation(3*x[0] + x[1] + 2*x[2] - x[3] <= 4)
    m.Equation(x[1] + 4*x[2] >= 1.5)
    m.Minimize(x[2] - x[0] - 3*x[1] - x[3] + x[0]**2 + 0.5*x[1]**2 + x[2]**2 + 0.5*x[3]**2 - x[0]*x[2] + x[2]*x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
