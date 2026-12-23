"""hs034

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 34 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  8 variables (0 integer), 5 equations, 5 slacks
Model:        3 variables, 5 constraints (0 equalities), 6 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions: exp
Reference:    -0.834032446726, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs034.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0))
    x.append(m.Var(1.05, lb=0))
    x.append(m.Var(2.9, lb=0))
    m.Equation(x[1] - m.exp(x[0]) >= 0)
    m.Equation(x[2] - m.exp(x[1]) >= 0)
    m.Equation(x[0] <= 100)
    m.Equation(x[1] <= 100)
    m.Equation(x[2] <= 10)
    m.Minimize(-x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
