"""hs005

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 5 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 2 equations, 0 slacks
Model:        2 variables, 2 constraints (2 equalities), 4 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: trigonometric; two-sided rows
Reference:    -1.91322296514, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs005.nl
Also in:      N5/hs5
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(2)]
    r0 = m.Var(0, lb=-1.5, ub=4)
    m.Equation(r0 == x[0])
    r1 = m.Var(0, lb=-3, ub=3)
    m.Equation(r1 == x[1])
    m.Minimize(2.5*x[1] - 1.5*x[0] + m.sin(x[0] + x[1]) + (x[0] - x[1])**2 + 1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
