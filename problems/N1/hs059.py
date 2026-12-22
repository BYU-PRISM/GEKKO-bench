"""hs059

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 59 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 3 equations, 3 slacks
Model:        2 variables, 3 constraints (0 equalities), 4 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; quadratic constraints; functions: exp
              division
Reference:    -7.80279023732, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs059.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(90, lb=0, ub=75))
    x.append(m.Var(10, lb=0, ub=65))
    m.Equation(x[0]*x[1] >= 700)
    m.Equation(x[1] - 0.008*x[0]**2 >= 0)
    m.Equation((x[1] - 50)**2 - 5*x[0] >= -275)
    m.Minimize(3.8112*x[0] + 6.8306*x[1] + 0.0020567*x[0]**3 - 1.0345e-05*x[0]**4 - 0.030234*(x[0]*x[1])
        + 0.00128134*(x[1]*x[0]**2) + 2.266e-07*(x[0]**4*x[1]) - 0.25645*x[1]**2 + 0.0034604*x[1]**3
        - 1.3514e-05*x[1]**4 + 28.106/(x[1] + 1) + 5.2375e-06*(x[0]**2*x[1]**2)
        + 6.3e-08*(x[0]**3*x[1]**2) - 7e-10*(x[0]**3*x[1]**3) - 0.0003405*(x[0]*x[1]**2)
        + 1.6638e-06*(x[0]*x[1]**3) + 2.8673*m.exp(0.0005*(x[0]*x[1])) - 3.5256e-05*(x[0]**3*x[1])
        - 0.12694*x[0]**2 - 75.196)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
