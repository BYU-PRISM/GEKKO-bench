"""price

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only
Reference:    -1.62899571972e-08, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       price.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1, lb=-10, ub=10) for _ in range(2)]
    m.Minimize((2*(x[0]**3*x[1]) - x[1]**3)**2 + (6*x[0] - x[1]**2 + x[1])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
