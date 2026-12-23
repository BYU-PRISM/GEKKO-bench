"""hs004

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 4 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 2 equations, 2 slacks
Model:        2 variables, 2 constraints (0 equalities), 3 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only
Reference:    2.66666666667, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs004.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1.125))
    x.append(m.Var(0.125))
    m.Equation(-x[0] <= -1)
    m.Equation(-x[1] <= 0)
    m.Minimize(x[1] + 0.3333333333333333*(x[0] + 1)**3)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
