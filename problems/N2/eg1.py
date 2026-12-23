"""eg1

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  simple nonlinear problem given as an example in Section 1.2.3 of the LANCELOT Manual
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 0 equations, 0 slacks
Model:        3 variables, 0 constraints (0 equalities), 1 linear or quadratic nonzero
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    -1.42930766994, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       eg1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0))
    x.append(m.Var(0, lb=-1, ub=1))
    x.append(m.Var(0, lb=1, ub=2))
    m.Minimize(x[1] + x[0]**2 + (x[1]*x[2])**4 + x[0]*x[2] + x[1]*m.sin(x[0] + x[2]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
