"""hs009

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 9 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 1 equation, 0 slacks
Model:        2 variables, 1 constraint (1 equalities), 2 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: trigonometric
Reference:    -0.50000098981, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs009.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(2)]
    m.Equation(4*x[0] - 3*x[1] == 0)
    m.Minimize(m.sin(3.14159*x[0]/12)*m.cos(3.14159*x[1]/16))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
