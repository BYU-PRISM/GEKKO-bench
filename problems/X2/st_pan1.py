"""st_pan1

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  7 variables (0 integer), 4 equations, 4 slacks
Model:        3 variables, 4 constraints (0 equalities), 12 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -5.283709184, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_pan1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(3)]
    m.Equation(10*x[0] + 0.2*x[1] - 0.1*x[2] <= 11)
    m.Equation(9*x[1] - 0.3*x[0] + 0.2*x[2] <= 8)
    m.Equation(0.4*x[1] - 0.1*x[0] + 11*x[2] <= 12)
    m.Equation(6*x[0] + 8*x[1] + 9*x[2] <= 18)
    m.Minimize(1.25*x[0] - 2.5*x[0]**2 - 5*x[1]**2 + 2.5*x[1] - 7.5*x[2]**2 + 5*x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
