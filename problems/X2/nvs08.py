"""nvs08

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  6 variables (2 integer), 3 equations, 3 slacks
Model:        3 variables, 3 constraints (0 equalities), 5 linear or quadratic nonzeros
Features:     nonconvex; mixed integer; inequality constraints only; quadratic constraints; nonlinear
              constraints; functions: sqrt division
Reference:    23.44972735, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       nvs08.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(1, lb=0.001, ub=200))
    x += [m.Var(1, lb=0, ub=200, integer=integer) for _ in range(2)]
    m.Equation(x[1] + 2*x[2] + m.sqrt(x[0]) >= 10)
    m.Equation(0.255036980362153*x[0] - x[2] + 0.240038406144983*x[1]**2 >= -3)
    m.Equation(x[2]**2 - 4*x[1] - 1/(x[0]**3*m.sqrt(x[0])) >= -12)
    m.Minimize((x[1] - 3)**2 + (x[2] - 2)**2 + (x[0] + 4)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
