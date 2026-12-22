"""HS21

Set:          Q1, Maros-Meszaros convex QP
Application:  Hock-Schittkowski QP
Type:         QP, minimize
Solver size:  3 variables (0 integer), 1 equation, 1 slack
Model:        2 variables, 1 constraint (0 equalities), 6 linear or quadratic nonzeros
Features:     convex; inequality constraints only
Reference:    -99.96, best known (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       HS21.QPS
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(2, lb=2, ub=50))
    x.append(m.Var(0, lb=-50, ub=50))
    m.Equation(10*x[0] - x[1] >= 10)
    m.Minimize(0.01*x[0]**2 + x[1]**2 - 100)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
