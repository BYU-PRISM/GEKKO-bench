"""hs081

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 81 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 3 equations, 0 slacks
Model:        5 variables, 3 constraints (3 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; quadratic constraints; nonlinear
              constraints; functions: exp
Reference:    0.0539498377345, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs081.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-2, lb=-2.3, ub=2.3))
    x.append(m.Var(2, lb=-2.3, ub=2.3))
    x.append(m.Var(2, lb=-3.2, ub=3.2))
    x += [m.Var(-1, lb=-3.2, ub=3.2) for _ in range(2)]
    m.Equation(x[0]**2 + x[1]**2 + x[2]**2 + x[3]**2 + x[4]**2 == 10)
    m.Equation(x[1]*x[2] - 5*(x[3]*x[4]) == 0)
    m.Equation(x[0]**3 + x[1]**3 == -1)
    m.Minimize(m.exp(x[0]*x[1]*x[2]*x[3]*x[4]) - 0.5*(x[0]**3 + x[1]**3 + 1)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
