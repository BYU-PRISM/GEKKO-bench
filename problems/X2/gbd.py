"""gbd

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MIQP, minimize
Solver size:  8 variables (3 integer), 4 equations, 4 slacks
Model:        4 variables, 4 constraints (0 equalities), 15 linear or quadratic nonzeros
Features:     convex; mixed binary; inequality constraints only
Reference:    2.2, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       gbd.nl
Also in:      X3/gbd
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0.2, lb=0.2, ub=1))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    m.Equation(3*x[0] - x[1] - x[2] <= 0)
    m.Equation(0.1*x[2] - x[0] + 0.25*x[3] <= 0)
    m.Equation(x[1] + x[2] + x[3] >= 2)
    m.Equation(x[1] + x[2] + 2*x[3] >= 2)
    m.Minimize(x[1] + x[2] + x[3] + 5*x[0]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
