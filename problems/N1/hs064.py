"""hs064

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 64 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 1 equation, 1 slack
Model:        3 variables, 1 constraint (0 equalities), 3 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions:
              division
Reference:    6299.84240512, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs064.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1, lb=1e-05) for _ in range(3)]
    m.Equation(4/x[0] + 32/x[1] + 120/x[2] <= 1)
    m.Minimize(5*x[0] + 20*x[1] + 10*x[2] + 50000/x[0] + 72000/x[1] + 144000/x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
