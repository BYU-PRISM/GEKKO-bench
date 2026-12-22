"""expfit

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  simple exponential fit in 2 variables
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: exp
Reference:    0.240510593999, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       expfit.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(2)]
    m.Minimize((x[0]*m.exp(0.25*x[1]) - 0.25)**2 + (x[0]*m.exp(0.5*x[1]) - 0.5)**2 + (x[0]*m.exp(0.75*x[1]) - 0.75)**2
        + (x[0]*m.exp(x[1]) - 1)**2 + (x[0]*m.exp(1.25*x[1]) - 1.25)**2 + (x[0]*m.exp(1.5*x[1]) - 1.5)**2
        + (x[0]*m.exp(1.75*x[1]) - 1.75)**2 + (x[0]*m.exp(2*x[1]) - 2)**2
        + (x[0]*m.exp(2.25*x[1]) - 2.25)**2 + (x[0]*m.exp(2.5*x[1]) - 2.5)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
