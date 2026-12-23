"""nvs06

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  2 variables (2 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; pure integer; bounds only; functions: division
Reference:    1.7703125, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       nvs06.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=1, ub=200, integer=integer) for _ in range(2)]
    m.Minimize(0.1*(x[0]**2 + (x[1]**2 + 1)/x[0]**2 + (x[0]**2*x[1]**2 + 100)/(x[0]*x[1])**4) + 1.2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
