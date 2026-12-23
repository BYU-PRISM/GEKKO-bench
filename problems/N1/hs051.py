"""hs051

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 51 in Hock-Schittkowski
Type:         QP, minimize
Solver size:  5 variables (0 integer), 3 equations, 0 slacks
Model:        5 variables, 3 constraints (3 equalities), 7 linear or quadratic nonzeros
Features:     convex; equality constraints only
Reference:    -2.19990002054e-07, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs051.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(2.5))
    x.append(m.Var(0.5))
    x.append(m.Var(2))
    x.append(m.Var(-1))
    x.append(m.Var(0.5))
    m.Equation(x[0] + 3*x[1] == 4)
    m.Equation(x[2] + x[3] - 2*x[4] == 0)
    m.Equation(x[1] - x[4] == 0)
    m.Minimize((x[0] - x[1])**2 + (x[1] + x[2] - 2)**2 + (x[3] - 1)**2 + (x[4] - 1)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
