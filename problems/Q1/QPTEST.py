"""QPTEST

Set:          Q1, Maros-Meszaros convex QP
Application:  Netlib LP with an added convex quadratic objective
Type:         QP, minimize
Solver size:  4 variables (0 integer), 2 equations, 2 slacks
Model:        2 variables, 2 constraints (0 equalities), 12 linear or quadratic nonzeros
Features:     convex; inequality constraints only
Reference:    4.371875, best known (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       QPTEST.QPS
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(0, lb=0))
    m.Equation(2*x[0] + x[1] >= 2)
    m.Equation(2*x[1] - x[0] <= 6)
    m.Minimize(1.5*x[0] - 2*x[1] + 4*x[0]**2 + 2*x[0]*x[1] + 5*x[1]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
