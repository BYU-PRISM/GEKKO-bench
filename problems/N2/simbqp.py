"""simbqp

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  3 variables (0 integer), 1 equation, 0 slacks
Model:        2 variables, 1 constraint (1 equalities), 2 linear or quadratic nonzeros
Features:     convex; equality constraints only; two-sided rows
Reference:    -6.50346764399e-09, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       simbqp.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(10))
    x.append(m.Var(1))
    r0 = m.Var(0, lb=0, ub=0.5)
    m.Equation(r0 == x[1])
    m.Minimize(x[1] + (x[1] - x[0])**2 + (2*x[0] + x[1])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
