"""hs041

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 41 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  8 variables (0 integer), 5 equations, 4 slacks
Model:        4 variables, 5 constraints (1 equalities), 8 linear or quadratic nonzeros
Features:     convexity not established
Reference:    1.92592539166, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs041.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(2, lb=0) for _ in range(4)]
    m.Equation(x[0] + 2*x[1] + 2*x[2] - x[3] == 0)
    m.Equation(x[0] <= 1)
    m.Equation(x[1] <= 1)
    m.Equation(x[2] <= 1)
    m.Equation(x[3] <= 2)
    m.Minimize(2 - x[0]*x[1]*x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
