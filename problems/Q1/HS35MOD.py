"""HS35MOD

Set:          Q1, Maros-Meszaros convex QP
Application:  Hock-Schittkowski QP
Type:         QP, minimize
Solver size:  3 variables (0 integer), 1 equation, 1 slack
Model:        2 variables, 1 constraint (0 equalities), 16 linear or quadratic nonzeros
Features:     convex; inequality constraints only; fixed variables
Reference:    0.25, best known (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       HS35MOD.QPS
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0))
    x.append(m.Param(0.5))
    x.append(m.Var(0, lb=0))
    m.Equation(-x[0] - x[1] - 2*x[2] >= -3)
    m.Minimize(2*x[0]**2 - 8*x[0] - 6*x[1] - 4*x[2] + 2*x[0]*x[1] + 2*x[0]*x[2] + 2*x[1]**2 + x[2]**2 + 9)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
