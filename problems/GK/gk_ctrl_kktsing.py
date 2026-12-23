"""gk_ctrl_kktsing

Set:          GK, Gekko models written for solver development
Application:  near-singular-KKT least-squares control case
Type:         QP, minimize
Solver size:  4 variables (0 integer), 2 equations, 2 slacks
Model:        2 variables, 2 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convex; inequality constraints only
Reference:    1.125, optimal (model author (HiGHS or exact value))
Checked:      model equals the source; same answer
Source:       gk_ctrl_kktsing.apm
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.5, lb=0, ub=3) for _ in range(2)]
    m.Equation(x[0] + x[1] <= 4.5)
    m.Equation(1.000001*x[0] + x[1] <= 4.50000225)
    m.Minimize((x[0] - 3)**2 + (x[1] - 3)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
