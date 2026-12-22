"""hs045

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 45 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 0 equations, 0 slacks
Model:        5 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only
Reference:    1.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs045.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=1))
    x.append(m.Var(0, lb=0, ub=2))
    x.append(m.Var(0, lb=0, ub=3))
    x.append(m.Var(0, lb=0, ub=4))
    x.append(m.Var(0, lb=0, ub=5))
    m.Minimize(2 - 0.008333333333333333*(x[0]*x[1]*x[2]*x[3]*x[4]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
