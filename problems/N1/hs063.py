"""hs063

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 63 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 2 equations, 0 slacks
Model:        3 variables, 2 constraints (2 equalities), 3 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    961.71517123, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs063.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(2, lb=0) for _ in range(3)]
    m.Equation(x[0]**2 + x[1]**2 + x[2]**2 == 25)
    m.Equation(8*x[0] + 14*x[1] + 7*x[2] == 56)
    m.Minimize(1000 - x[0]**2 - 2*x[1]**2 - x[2]**2 - x[0]*x[1] - x[0]*x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
