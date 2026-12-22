"""hs031

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 31 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  7 variables (0 integer), 4 equations, 1 slack
Model:        3 variables, 4 constraints (3 equalities), 3 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; two-sided rows
Reference:    5.99999993002, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs031.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(3)]
    m.Equation(x[0]*x[1] >= 1)
    r0 = m.Var(0, lb=-10, ub=10)
    m.Equation(r0 == x[0])
    r1 = m.Var(1, lb=1, ub=10)
    m.Equation(r1 == x[1])
    r2 = m.Var(0, lb=-10, ub=1)
    m.Equation(r2 == x[2])
    m.Minimize(9*x[0]**2 + x[1]**2 + 9*x[2]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
