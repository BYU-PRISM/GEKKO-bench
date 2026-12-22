"""hs028

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 28 in Hock-Schittkowski
Type:         QP, minimize
Solver size:  3 variables (0 integer), 1 equation, 0 slacks
Model:        3 variables, 1 constraint (1 equalities), 3 linear or quadratic nonzeros
Features:     convex; equality constraints only
Reference:    -9.66974766925e-09, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs028.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-4))
    x += [m.Var(1) for _ in range(2)]
    m.Equation(x[0] + 2*x[1] + 3*x[2] == 1)
    m.Minimize((x[0] + x[1])**2 + (x[1] + x[2])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
