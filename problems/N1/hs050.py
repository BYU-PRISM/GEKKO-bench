"""hs050

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 50 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 3 equations, 0 slacks
Model:        5 variables, 3 constraints (3 equalities), 9 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only
Reference:    -3.99989993205e-07, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs050.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(35))
    x.append(m.Var(-31))
    x.append(m.Var(11))
    x.append(m.Var(5))
    x.append(m.Var(-5))
    m.Equation(x[0] + 2*x[1] + 3*x[2] == 6)
    m.Equation(x[1] + 2*x[2] + 3*x[3] == 6)
    m.Equation(x[2] + 2*x[3] + 3*x[4] == 6)
    m.Minimize((x[0] - x[1])**2 + (x[1] - x[2])**2 + (x[2] - x[3])**4 + (x[3] - x[4])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
