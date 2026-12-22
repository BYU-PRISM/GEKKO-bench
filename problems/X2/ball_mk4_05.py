"""ball_mk4_05

Set:          X2, MINLPLib
Application:  Geometry
Type:         MINLP, minimize
Solver size:  11 variables (10 integer), 1 equation, 1 slack
Model:        10 variables, 1 constraint (0 equalities), 10 linear or quadratic nonzeros
Features:     infeasible; convex; pure integer; inequality constraints only; quadratic constraints
Reference:    infeasible (SCIP on the source file)
Checked:      model equals the source; not solved in the time limit
Source:       ball_mk4_05.nl
Also in:      X3/ball_mk4_05
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=-100, integer=integer) for _ in range(10)]
    m.Equation(100*x[8]**2 - 98*x[8] + 100*x[7]**2 - 98*x[7] + 100*x[6]**2 - 98*x[6] + 100*x[5]**2 - 98*x[5]
        + 100*x[4]**2 - 98*x[4] + 100*x[3]**2 - 98*x[3] + 100*x[2]**2 - 98*x[2] + 100*x[1]**2 - 98*x[1]
        + 100*x[0]**2 - 98*x[0] + 100*x[9]**2 - 98*x[9] - 2*(x[8]*x[7]) - 2*(x[8]*x[7]) - 2*(x[6]*x[5])
        - 2*(x[6]*x[5]) - 2*(x[4]*x[3]) - 2*(x[4]*x[3]) - 2*(x[2]*x[1]) - 2*(x[2]*x[1]) - 2*(x[0]*x[9])
        - 2*(x[0]*x[9]) <= -1)
    m.Minimize(9*x[0] + 8*x[1] + 7*x[2] + 6*x[3] + 5*x[4] + 4*x[5] + 3*x[6] + 2*x[7] + x[8] + 10*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
