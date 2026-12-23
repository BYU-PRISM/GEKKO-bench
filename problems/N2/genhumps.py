"""genhumps

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  multi-dimensional variant of HUMPS, a two dimensional function with a lot of humps
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 0 equations, 0 slacks
Model:        5 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: trigonometric
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       genhumps.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-506))
    x += [m.Var(506.2) for _ in range(4)]
    m.Minimize(m.sin(2*x[0])**2*m.sin(2*x[1])**2 + 0.05*x[0]**2 + 0.05*x[1]**2 + m.sin(2*x[1])**2*m.sin(2*x[2])**2
        + 0.05*x[1]**2 + 0.05*x[2]**2 + m.sin(2*x[2])**2*m.sin(2*x[3])**2 + 0.05*x[2]**2 + 0.05*x[3]**2
        + m.sin(2*x[3])**2*m.sin(2*x[4])**2 + 0.05*x[3]**2 + 0.05*x[4]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
