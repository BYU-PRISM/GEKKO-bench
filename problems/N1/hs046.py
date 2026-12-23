"""hs046

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 46 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 2 equations, 0 slacks
Model:        5 variables, 2 constraints (2 equalities), 1 linear or quadratic nonzero
Features:     convexity not established; equality constraints only; nonlinear constraints; functions:
              trigonometric
Reference:    -1.62672639581e-07, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs046.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.7071067811865476))
    x.append(m.Var(0.5))
    x += [m.Var(2) for _ in range(2)]
    x.append(m.Var(1.75))
    m.Equation(x[0]**2*x[2] + m.sin(x[2] - x[3]) == 1)
    m.Equation(x[4] + x[1]**4*x[2]**2 == 2)
    m.Minimize((x[0] - x[4])**2 + (x[1] - 1)**2 + (x[2] - 1)**4 + (x[3] - 1)**6)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
