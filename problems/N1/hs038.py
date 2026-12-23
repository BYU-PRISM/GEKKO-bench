"""hs038

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 38 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only
Reference:    -4.20182577237e-07, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs038.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-3, lb=-10, ub=10))
    x.append(m.Var(-1, lb=-10, ub=10))
    x.append(m.Var(-3, lb=-10, ub=10))
    x.append(m.Var(-1, lb=-10, ub=10))
    m.Minimize(100*(x[1] - x[0]**2)**2 + (1 - x[0])**2 + 90*(x[3] - x[2]**2)**2 + (1 - x[2])**2 + 10.1*(x[1] - 1)**2
        + 10.1*(x[3] - 1)**2 + 19.8*((x[1] - 1)*(x[3] - 1)))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
