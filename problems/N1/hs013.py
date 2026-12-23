"""hs013

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 13 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 1 equation, 1 slack
Model:        2 variables, 1 constraint (0 equalities), 1 linear or quadratic nonzero
Features:     convexity not established; inequality constraints only; nonlinear constraints
Reference:    1.0, optimal (closed-form optimum)
Checked:      model equals the source; same answer within the solver tolerance
Source:       hs013.nl
Also in:      ILS1/hs13_diagnostic
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(-2, lb=0) for _ in range(2)]
    m.Equation((1 - x[0])**3 - x[1] >= 0)
    m.Minimize((x[0] - 2)**2 + x[1]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
