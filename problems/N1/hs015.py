"""hs015

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 15 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 3 equations, 3 slacks
Model:        2 variables, 3 constraints (0 equalities), 2 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; quadratic constraints
Reference:    306.49997548, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs015.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-2))
    x.append(m.Var(1))
    m.Equation(x[0]*x[1] >= 1)
    m.Equation(x[0] + x[1]**2 >= 0)
    m.Equation(x[0] <= 0.5)
    m.Minimize(100*(x[1] - x[0]**2)**2 + (1 - x[0])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
