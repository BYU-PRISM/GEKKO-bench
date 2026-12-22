"""pfit3

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  The problem is to fit a model containing a pole, given data for values, first and second
              derivatives at two distinct points. The problem is not convex
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 0 equations, 0 slacks
Model:        3 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     unbounded; convexity not established; unconstrained; functions: powers
Reference:    unbounded (SCIP on the source file)
Checked:      model equals the source; feasible, no reference
Source:       pfit3.nl
Also in:      N2/pfit3ls
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1))
    x.append(m.Var(0))
    x.append(m.Var(1))
    m.Minimize((x[0]*x[1]*x[2] - 0.5*(x[0]*(x[0] + 1)*x[1]*x[2]**2) - x[1]*(1 - (x[2] + 1)**(-x[0])) + 56.888888888888886)**2
        + (x[0]*x[1]*x[2]*(1 - (x[2] + 1)**(-x[0] - 1)) - x[0]*(x[0] + 1)*x[1]*x[2]**2 + 126.22222222222223)**2
        + (143.40740740740742 - x[0]*(x[0] + 1)*x[1]*x[2]**2*(1 - (x[2] + 1)**(-x[0] - 2)))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
