"""sim2bqp

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 1 linear or quadratic nonzero
Features:     convex; bounds only
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       sim2bqp.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(10))
    x.append(m.Var(1, lb=0, ub=0.5))
    m.Minimize(x[1] + (x[1] - x[0])**2 + (x[0] + x[1])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
