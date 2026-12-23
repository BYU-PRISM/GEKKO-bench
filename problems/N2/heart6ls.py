"""heart6ls

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Dipole model of the heart (6 x 6 version). This is a least-squares variant of problem HEART6
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 0 equations, 0 slacks
Model:        6 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     unbounded; convexity not established; unconstrained
Reference:    unbounded (SCIP on the source file)
Checked:      model equals the source; feasible, no reference
Source:       heart6ls.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(2)]
    x += [m.Var(1) for _ in range(4)]
    m.Minimize((x[2]*x[0] + x[3]*(-x[0] - 0.816) - x[4]*x[1] - x[5]*(-x[1] - 0.017) + 1.826)**2
        + (x[4]*x[0] + x[5]*(-x[0] - 0.816) + x[2]*x[1] + x[3]*(-x[1] - 0.017) + 0.754)**2
        + (x[0]*(x[2]**2 - x[4]**2) - 2*(x[1]*x[2]*x[4]) + (-x[0] - 0.816)*(x[3]**2 - x[5]**2)
        - 2*((-x[1] - 0.017)*x[3]*x[5]) + 4.839)**2
        + (x[1]*(x[2]**2 - x[4]**2) + 2*(x[0]*x[2]*x[4]) + (-x[1] - 0.017)*(x[3]**2 - x[5]**2)
        + 2*((-x[0] - 0.816)*x[3]*x[5]) + 3.259)**2
        + (x[0]*x[2]*(x[2]**2 - 3*x[4]**2) + x[1]*x[4]*(x[4]**2 - 3*x[2]**2)
        + (-x[0] - 0.816)*x[3]*(x[3]**2 - 3*x[5]**2) + (-x[1] - 0.017)*x[5]*(x[5]**2 - 3*x[3]**2) + 14.023)**2
        + (x[1]*x[2]*(x[2]**2 - 3*x[4]**2) - x[0]*x[4]*(x[4]**2 - 3*x[2]**2)
        + (-x[1] - 0.017)*x[3]*(x[3]**2 - 3*x[5]**2) - (-x[0] - 0.816)*x[5]*(x[5]**2 - 3*x[3]**2) - 15.467)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
