"""nvs10

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  4 variables (2 integer), 2 equations, 2 slacks
Model:        2 variables, 2 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convex; pure integer; inequality constraints only; quadratic constraints
Reference:    -310.8, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       nvs10.nl
Also in:      X1/nvs10, X3/nvs10
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=0, ub=200, integer=integer) for _ in range(2)]
    m.Equation(-(9*x[0]**2) - 10*(x[0]*x[1]) - 8*x[1]**2 >= -583)
    m.Equation(-(6*x[0]**2) - 8*(x[0]*x[1]) - 6*x[1]**2 >= -441)
    m.Minimize(7*x[0]**2 + 6*x[1]**2 - 35*x[0] - 80.4*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
