"""brownbs

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Brown badly scaled problem in 2 variables. This problem is a sum of n-1 sets of 3 groups, one of
              then involving a nonlinear element and all being of the least square
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained
Reference:    0.0, optimal (closed-form optimum)
Checked:      model equals the source; same answer
Source:       brownbs.nl
Also in:      ILS1/brown_bs_canonical
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(2)]
    m.Minimize((x[0] - 1000000)**2 + (x[1] - 2e-06)**2 + (x[0]*x[1] - 2)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
