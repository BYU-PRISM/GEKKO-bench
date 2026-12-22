"""hs006

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 6 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 1 equation, 0 slacks
Model:        2 variables, 1 constraint (1 equalities), 1 linear or quadratic nonzero
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    -1.0000267917e-08, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs006.nl
Also in:      N5/hs6
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-1.2))
    x.append(m.Var(1))
    m.Equation(10*x[1] - 10*x[0]**2 == 0)
    m.Minimize((1 - x[0])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
