"""hs010

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 10 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 1 equation, 1 slack
Model:        2 variables, 1 constraint (0 equalities), 2 linear or quadratic nonzeros
Features:     convex; inequality constraints only; quadratic constraints
Reference:    -1.00000014778, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs010.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-10))
    x.append(m.Var(10))
    m.Equation(2*(x[0]*x[1]) - 3*x[0]**2 - x[1]**2 >= -1)
    m.Minimize(x[0] - x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
