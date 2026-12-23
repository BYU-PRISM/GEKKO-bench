"""hs024

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 24 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 3 equations, 3 slacks
Model:        2 variables, 3 constraints (0 equalities), 6 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only
Reference:    -1.00000004863, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs024.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1, lb=0))
    x.append(m.Var(0.5, lb=0))
    m.Equation(0.5773502691896258*x[0] - x[1] >= 0)
    m.Equation(x[0] + 1.7320508075688772*x[1] >= 0)
    m.Equation(-x[0] - 1.7320508075688772*x[1] >= -6)
    m.Minimize(0.021383343303319476*(((x[0] - 3)**2 - 9)*x[1]**3))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
