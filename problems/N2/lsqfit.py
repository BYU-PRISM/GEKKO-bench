"""lsqfit

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  elementary constrained linear least-squares fit
Type:         QP, minimize
Solver size:  3 variables (0 integer), 1 equation, 1 slack
Model:        2 variables, 1 constraint (0 equalities), 2 linear or quadratic nonzeros
Features:     convex; inequality constraints only
Reference:    0.0337863193121, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       lsqfit.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0))
    m.Equation(x[0] + x[1] <= 0.85)
    m.Minimize(0.5*(0.1*x[0] + x[1] - 0.25)**2 + 0.5*(0.3*x[0] + x[1] - 0.3)**2 + 0.5*(0.5*x[0] + x[1] - 0.625)**2
        + 0.5*(0.7*x[0] + x[1] - 0.701)**2 + 0.5*(0.9*x[0] + x[1] - 1)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
