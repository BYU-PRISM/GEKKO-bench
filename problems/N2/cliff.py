"""cliff

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  The "cliff problem" in 2 variables
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 2 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: exp
Reference:    0.199785741723, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       cliff.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0))
    x.append(m.Var(-1))
    m.Minimize(x[1] - x[0] + (0.01*x[0] - 0.03)**2 + m.exp(20*(x[0] - x[1])))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
