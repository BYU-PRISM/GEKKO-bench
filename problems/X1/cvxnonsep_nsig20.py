"""cvxnonsep_nsig20

Set:          X1, SHOT test sets
Application:  Test Problem
Type:         MINLP, minimize
Solver size:  21 variables (10 integer), 1 equation, 1 slack
Model:        20 variables, 1 constraint (0 equalities), 20 linear or quadratic nonzeros
Features:     convex; mixed integer; inequality constraints only; nonlinear constraints; functions: powers
Reference:    80.9492954597, best known (Gekko with APOPT, feasible in the source model)
Checked:      model equals the source; feasible, better than the previous reference
Source:       cvxnonsep_nsig20.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1e-05, lb=1e-05, ub=10) for _ in range(10)]
    x += [m.Var(1, lb=1, ub=10, integer=integer) for _ in range(10)]
    m.Equation(-(0.2*(x[10]**0.065*x[11]**0.004*x[12]**0.084*x[13]**0.093*x[14]**0.06*x[15]**0.075*x[16]**0.074*x[17]**0.039*x[18]**0.065*x[19]**0.017*x[0]**0.07*x[1]**0.03*x[2]**0.028*x[3]**0.005*x[4]**0.01*x[5]**0.082*x[6]**0.069*x[7]**0.032*x[8]**0.095*x[9]**0.003)) <= -1)
    m.Minimize(1.5*x[10] + 0.51*x[11] + 1.01*x[12] + 1.4*x[13] + 1.78*x[14] + 1.92*x[15] + 1.09*x[16] + 0.48*x[17]
        + 0.67*x[18] + 0.52*x[19] + 1.68*x[0] + 0.51*x[1] + 1.63*x[2] + 0.49*x[3] + 1.86*x[4] + 0.7*x[5]
        + 0.39*x[6] + 0.5*x[7] + 1.23*x[8] + 0.95*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
