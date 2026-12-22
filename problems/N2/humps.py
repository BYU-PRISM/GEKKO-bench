"""humps

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  two dimensional function with a lot of humps. The density of humps increases with the parameter
              ZETA, making the problem more difficult. The problem is nonconvex
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: trigonometric
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       humps.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-506))
    x.append(m.Var(-506.2))
    m.Minimize(0.05*x[0]**2 + 0.05*x[1]**2 + (m.sin(20*x[0])*m.sin(20*x[1]))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
