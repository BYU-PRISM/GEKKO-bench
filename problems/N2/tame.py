"""tame

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  simple constrained linear least-squares problem
Type:         QP, minimize
Solver size:  2 variables (0 integer), 1 equation, 0 slacks
Model:        2 variables, 1 constraint (1 equalities), 2 linear or quadratic nonzeros
Features:     convex; equality constraints only
Reference:    -9.98547643492e-09, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       tame.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(2)]
    m.Equation(x[0] + x[1] == 1)
    m.Minimize((x[0] - x[1])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
