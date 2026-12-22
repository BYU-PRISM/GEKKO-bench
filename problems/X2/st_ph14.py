"""st_ph14

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  13 variables (0 integer), 10 equations, 10 slacks
Model:        3 variables, 10 constraints (0 equalities), 24 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -229.7222222, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_ph14.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(3)]
    m.Equation(x[0] <= 4)
    m.Equation(x[1] <= 4)
    m.Equation(x[2] <= 4)
    m.Equation(2*x[0] + 3*x[1] + 4*x[2] <= 35)
    m.Equation(2*x[0] + 3*x[1] - 4*x[2] <= 19)
    m.Equation(2*x[0] - 3*x[1] + 4*x[2] <= 23)
    m.Equation(3*x[1] - 2*x[0] + 4*x[2] <= 27)
    m.Equation(2*x[0] - 3*x[1] - 4*x[2] <= 7)
    m.Equation(4*x[2] - 2*x[0] - 3*x[1] <= 15)
    m.Equation(3*x[1] - 2*x[0] - 4*x[2] <= 11)
    m.Minimize(4*x[2] - 3.5*x[0]**2 - 35*x[0] - 0.5*x[1]**2 - 3*x[1] - 2*x[2]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
