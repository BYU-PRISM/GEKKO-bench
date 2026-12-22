"""hs047

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 47 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 3 equations, 0 slacks
Model:        5 variables, 3 constraints (3 equalities), 3 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; quadratic constraints; nonlinear
              constraints
Reference:    -0.0267152473096, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       hs047.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(2))
    x.append(m.Var(1.4142135623730951))
    x.append(m.Var(-1))
    x.append(m.Var(0.5))
    x.append(m.Var(0.5857864376269049))
    m.Equation(x[0] + x[1]**2 + x[2]**3 == 3)
    m.Equation(x[1] + x[4] - x[2]**2 == 1)
    m.Equation(x[0]*x[3] == 1)
    m.Minimize((x[0] - x[1])**2 + (x[1] - x[2])**3 + (x[2] - x[4])**4 + (x[4] - x[3])**4)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
