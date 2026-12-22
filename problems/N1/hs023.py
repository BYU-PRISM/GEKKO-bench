"""hs023

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 23 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  7 variables (0 integer), 5 equations, 5 slacks
Model:        2 variables, 5 constraints (0 equalities), 4 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; quadratic constraints
Reference:    1.99999995003, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs023.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(3, lb=-50, ub=50))
    x.append(m.Var(1, lb=-50, ub=50))
    m.Equation(x[0]**2 + x[1]**2 >= 1)
    m.Equation(9*x[0]**2 + x[1]**2 >= 9)
    m.Equation(x[0]**2 - x[1] >= 0)
    m.Equation(x[1]**2 - x[0] >= 0)
    m.Equation(x[0] + x[1] >= 1)
    m.Minimize(x[0]**2 + x[1]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
