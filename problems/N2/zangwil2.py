"""zangwil2

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Zangwill's problem in 2 variables
Type:         QP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 2 linear or quadratic nonzeros
Features:     convex; unconstrained
Reference:    -18.2000006607, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       zangwil2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(3))
    x.append(m.Var(8))
    m.Minimize(1.0666666666666667*x[0]**2 - 3.7333333333333334*x[0] - 17.066666666666666*x[1]
        + 1.0666666666666667*x[1]**2 - 0.5333333333333333*(x[0]*x[1]) + 66.06666666666666)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
