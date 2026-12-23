"""hs072

Set:          N1, Hock-Schittkowski
Application:  optimal sample size, no. 72 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  10 variables (0 integer), 6 equations, 6 slacks
Model:        4 variables, 6 constraints (0 equalities), 8 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions:
              division
Reference:    727.673066776, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs072.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1, lb=0.001) for _ in range(4)]
    m.Equation(4/x[0] + 2.25/x[1] + 1/x[2] + 0.25/x[3] <= 0.0401)
    m.Equation(0.16/x[0] + 0.36/x[1] + 0.64/x[2] + 0.64/x[3] <= 0.010085)
    m.Equation(x[0] <= 400000)
    m.Equation(x[1] <= 300000)
    m.Equation(x[2] <= 200000)
    m.Equation(x[3] <= 100000)
    m.Minimize(x[0] + x[1] + x[2] + x[3] + 1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
