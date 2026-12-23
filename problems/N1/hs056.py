"""hs056

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 56 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  7 variables (0 integer), 4 equations, 0 slacks
Model:        7 variables, 4 constraints (4 equalities), 6 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; nonlinear constraints; functions:
              trigonometric
Reference:    -3.45600001247, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs056.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.509739678831507, lb=0) for _ in range(3)]
    x.append(m.Var(0.9851107833377457, lb=0))
    x += [m.Var(1, lb=0) for _ in range(3)]
    m.Equation(x[4] - 4.2*m.sin(x[0])**2 == 0)
    m.Equation(x[5] - 4.2*m.sin(x[1])**2 == 0)
    m.Equation(x[6] - 4.2*m.sin(x[2])**2 == 0)
    m.Equation(x[4] + 2*x[5] + 2*x[6] - 7.2*m.sin(x[3])**2 == 0)
    m.Minimize(-(x[4]*x[5]*x[6]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
