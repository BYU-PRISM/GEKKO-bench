"""hs032

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 32 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 2 equations, 1 slack
Model:        3 variables, 2 constraints (1 equalities), 5 linear or quadratic nonzeros
Features:     convexity not established; nonlinear constraints
Reference:    0.99999995003, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs032.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.1, lb=0))
    x.append(m.Var(0.7, lb=0))
    x.append(m.Var(0.2, lb=0))
    m.Equation(6*x[1] + 4*x[2] - x[0]**3 >= 3)
    m.Equation(x[0] + x[1] + x[2] == 1)
    m.Minimize((x[0] + 3*x[1] + x[2])**2 + 4*(x[0] - x[1])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
