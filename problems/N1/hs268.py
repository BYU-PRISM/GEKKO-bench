"""hs268

Set:          N1, Hock-Schittkowski
Application:  quadratic programming problem
Type:         QP, minimize
Solver size:  10 variables (0 integer), 5 equations, 5 slacks
Model:        5 variables, 5 constraints (0 equalities), 30 linear or quadratic nonzeros
Features:     convex; inequality constraints only
Reference:    -8.9486638899e-07, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs268.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(5)]
    m.Equation(-x[0] - x[1] - x[2] - x[3] - x[4] >= -5)
    m.Equation(10*x[0] + 10*x[1] - 3*x[2] + 5*x[3] + 4*x[4] >= 20)
    m.Equation(x[1] - 8*x[0] - 2*x[2] - 5*x[3] + 3*x[4] >= -40)
    m.Equation(8*x[0] - x[1] + 2*x[2] + 5*x[3] - 3*x[4] >= 11)
    m.Equation(3*x[2] - 4*x[0] - 2*x[1] - 5*x[3] + x[4] >= -30)
    m.Minimize(18340*x[0] - 34198*x[1] + 4542*x[2] + 8672*x[3] + 86*x[4] + 10197*(x[0]*x[0]) - 12454*(x[0]*x[1])
        - 1013*(x[0]*x[2]) + 1948*(x[0]*x[3]) + 329*(x[0]*x[4]) - 12454*(x[1]*x[0]) + 20909*(x[1]*x[1])
        - 1733*(x[1]*x[2]) - 4914*(x[1]*x[3]) - 186*(x[1]*x[4]) - 1013*(x[2]*x[0]) - 1733*(x[2]*x[1])
        + 1755*(x[2]*x[2]) + 1089*(x[2]*x[3]) - 174*(x[2]*x[4]) + 1948*(x[3]*x[0]) - 4914*(x[3]*x[1])
        + 1089*(x[3]*x[2]) + 1515*(x[3]*x[3]) - 22*(x[3]*x[4]) + 329*(x[4]*x[0]) - 186*(x[4]*x[1])
        - 174*(x[4]*x[2]) - 22*(x[4]*x[3]) + 27*(x[4]*x[4]) + 14463)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
