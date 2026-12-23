"""st_ph15

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  8 variables (0 integer), 4 equations, 4 slacks
Model:        4 variables, 4 constraints (0 equalities), 16 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -392.7037037, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_ph15.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(4)]
    m.Equation(x[0] - x[1] + 3*x[2] - 2*x[3] <= 6)
    m.Equation(4*x[1] - x[0] + x[2] - 2*x[3] <= 7)
    m.Equation(2*x[0] + x[1] + 2*x[2] + x[3] <= 29)
    m.Equation(x[0] - x[1] + x[2] + x[3] <= 11)
    m.Minimize(16*x[0] - 4*x[0]**2 - 0.5*x[1]**2 + x[1] - 2.5*x[2]**2 + 15*x[2] - x[3]**2 + 8*x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
