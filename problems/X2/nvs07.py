"""nvs07

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  5 variables (3 integer), 2 equations, 2 slacks
Model:        3 variables, 2 constraints (0 equalities), 5 linear or quadratic nonzeros
Features:     nonconvex; pure integer; inequality constraints only; nonlinear constraints
Reference:    4.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       nvs07.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=0, ub=200, integer=integer) for _ in range(3)]
    m.Equation(3*x[2] + x[1]**2*x[0] + 5*x[1] >= 10)
    m.Equation(x[2] - x[1] >= 2.66)
    m.Minimize(5*x[1] + x[2] + 2*x[0]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
