"""st_e26

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  6 variables (0 integer), 4 equations, 4 slacks
Model:        2 variables, 4 constraints (0 equalities), 8 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -185.7792, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_e26.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=30))
    m.Equation(0.7*x[0] + x[1] <= 6.3)
    m.Equation(0.5*x[0] + 0.8333*x[1] <= 6)
    m.Equation(x[0] + 0.6*x[1] <= 7.08)
    m.Equation(0.1*x[0] + 0.25*x[1] <= 1.35)
    m.Minimize(-(3*x[0]**2) - 5*x[0] - 3*x[1]**2 - 5*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
