"""hs35mod

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 35 in Hock-Schittkowski
Type:         QP, minimize
Solver size:  4 variables (0 integer), 2 equations, 1 slack
Model:        3 variables, 2 constraints (1 equalities), 7 linear or quadratic nonzeros
Features:     convex
Reference:    0.249999905014, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs35mod.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.5, lb=0) for _ in range(3)]
    m.Equation(-x[0] - x[1] - 2*x[2] >= -3)
    m.Equation(x[1] == 0.5)
    m.Minimize(2*x[0]**2 - 8*x[0] - 6*x[1] - 4*x[2] + 2*x[1]**2 + x[2]**2 + 2*(x[0]*x[1]) + 2*(x[0]*x[2]) + 9)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
