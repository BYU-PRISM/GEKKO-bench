"""st_e27

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MIQP, minimize
Solver size:  10 variables (2 integer), 6 equations, 6 slacks
Model:        4 variables, 6 constraints (0 equalities), 14 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; inequality constraints only
Reference:    2.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_e27.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=6))
    x.append(m.Var(0, lb=0, ub=5))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    m.Equation(3*x[1] - x[0] <= 5)
    m.Equation(2*x[0] - x[1] <= 5)
    m.Equation(x[1] - 2*x[0] <= 0)
    m.Equation(x[0] - 3*x[1] <= 0)
    m.Equation(x[0] - 6*x[2] <= 0)
    m.Equation(x[1] - 5*x[3] <= 0)
    m.Minimize(2*x[2] + 2*x[3] - x[0]**2 + 4*x[0] - x[1]**2 + 2*x[1] + 2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
