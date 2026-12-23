"""hs3mod

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 3 in Hock-Schittkowski
Type:         QP, minimize
Solver size:  3 variables (0 integer), 1 equation, 1 slack
Model:        2 variables, 1 constraint (0 equalities), 2 linear or quadratic nonzeros
Features:     convex; inequality constraints only
Reference:    -1.98851908048e-08, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs3mod.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(10))
    x.append(m.Var(1))
    m.Equation(x[1] >= 0)
    m.Minimize(x[1] + (x[1] - x[0])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
