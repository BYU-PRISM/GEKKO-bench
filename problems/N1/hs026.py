"""hs026

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 26 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 1 equation, 0 slacks
Model:        3 variables, 1 constraint (1 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; nonlinear constraints
Reference:    -4.85138054018e-07, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs026.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-2.6))
    x += [m.Var(2) for _ in range(2)]
    m.Equation((x[1]**2 + 1)*x[0] + x[2]**4 == 3)
    m.Minimize((x[0] - x[1])**2 + (x[1] - x[2])**4)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
