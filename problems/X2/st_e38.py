"""st_e38

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  7 variables (2 integer), 3 equations, 3 slacks
Model:        4 variables, 3 constraints (0 equalities), 4 linear or quadratic nonzeros
Features:     nonconvex; mixed integer; inequality constraints only; nonlinear constraints
Reference:    7197.727149, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_e38.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(40, lb=40, ub=80))
    x.append(m.Var(20, lb=20, ub=60))
    x.append(m.Var(18, lb=18, ub=100, integer=integer))
    x.append(m.Var(10, lb=10, ub=100, integer=integer))
    m.Equation(3.1415927*(x[0]**2*x[1] + 1.33333333333333*x[0]**3) >= 1296000)
    m.Equation(0.0193*x[0] - 0.0625*x[2] <= 0)
    m.Equation(0.00954*x[0] - 0.0625*x[3] <= 0)
    m.Minimize(0.0389*(x[2]*x[0]*x[1]) + 0.1111312*(x[0]**2*x[3]) + 0.012348046875*(x[2]**2*x[1])
        + 0.0775*(x[2]**2*x[0]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
