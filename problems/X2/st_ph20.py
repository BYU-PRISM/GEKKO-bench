"""st_ph20

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  12 variables (0 integer), 9 equations, 9 slacks
Model:        3 variables, 9 constraints (0 equalities), 25 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -158.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_ph20.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(3)]
    m.Equation(4*x[2] - 4*x[0] - 3*x[1] <= 30)
    m.Equation(4*x[0] + 9*x[1] - 2*x[2] <= 114)
    m.Equation(2*x[1] - x[2] <= 8)
    m.Equation(2*x[0] + 15*x[1] - 8*x[2] <= 64)
    m.Equation(x[1] <= 14)
    m.Equation(3*x[1] - 4*x[0] - 2*x[2] <= -18)
    m.Equation(4*x[0] - 9*x[1] + 4*x[2] <= -6)
    m.Equation(5*x[1] - 6*x[0] - 4*x[2] <= -40)
    m.Equation(4*x[0] - 9*x[1] - 3*x[2] <= -132)
    m.Minimize(x[2] - x[0]**2 + 15*x[0] - x[1]**2 - 2*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
