"""geartrain

Set:          X5, MacMINLP
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  4 variables (4 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; pure integer; bounds only; functions: division
Reference:    1.82738023324e-08, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       geartrain.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=12, ub=60, integer=integer) for _ in range(4)]
    m.Minimize((0.14427932477276006 - x[2]*x[1]/(x[0]*x[3]))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
