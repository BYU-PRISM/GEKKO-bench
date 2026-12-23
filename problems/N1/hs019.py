"""hs019

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 19 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 4 equations, 2 slacks
Model:        2 variables, 4 constraints (2 equalities), 2 linear or quadratic nonzeros
Features:     convexity not established; quadratic constraints; two-sided rows
Reference:    -6961.81469231, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs019.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(20.1))
    x.append(m.Var(5.84))
    m.Equation((x[0] - 5)**2 + (x[1] - 5)**2 >= 100)
    m.Equation((x[1] - 5)**2 + (x[0] - 6)**2 <= 82.81)
    r0 = m.Var(13, lb=13, ub=100)
    m.Equation(r0 == x[0])
    r1 = m.Var(0, lb=0, ub=100)
    m.Equation(r1 == x[1])
    m.Minimize((x[0] - 10)**3 + (x[1] - 20)**3)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
