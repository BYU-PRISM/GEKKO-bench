"""cvxnonsep_pcon20

Set:          X1, SHOT test sets
Application:  Test Problem
Type:         MINLP, minimize
Solver size:  21 variables (10 integer), 1 equation, 1 slack
Model:        20 variables, 1 constraint (0 equalities), 20 linear or quadratic nonzeros
Features:     convex; mixed integer; inequality constraints only; nonlinear constraints; functions: powers
Reference:    -21.512301202, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       cvxnonsep_pcon20.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=5) for _ in range(10)]
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(10)]
    m.Equation((2**(x[10] + x[11]) + 2**(x[11] + x[12]) + 2**(x[12] + x[13]) + 2**(x[13] + x[14]) + 2**(x[14] + x[15])
        + 2**(x[15] + x[16]) + 2**(x[16] + x[17]) + 2**(x[17] + x[18]) + 2**(x[18] + x[19])
        + 2**(x[19] + x[0]) + 2**(x[0] + x[1]) + 2**(x[1] + x[2]) + 2**(x[2] + x[3]) + 2**(x[3] + x[4])
        + 2**(x[4] + x[5]) + 2**(x[5] + x[6]) + 2**(x[6] + x[7]) + 2**(x[7] + x[8]) + 2**(x[8] + x[9]))**2 <= 57600)
    m.Minimize(-(0.53*x[10]) - 0.65*x[11] - 0.49*x[12] - 0.82*x[13] - 0.88*x[14] - 0.97*x[15] - 0.53*x[16]
        - 0.33*x[17] - 0.11*x[18] - 0.61*x[19] - 0.78*x[0] - 0.09*x[1] - 0.27*x[2] - 0.15*x[3] - 0.28*x[4]
        - 0.44*x[5] - 0.53*x[6] - 0.46*x[7] - 0.88*x[8] - 0.15*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
