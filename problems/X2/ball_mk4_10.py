"""ball_mk4_10

Set:          X2, MINLPLib
Application:  Geometry
Type:         MINLP, minimize
Solver size:  21 variables (20 integer), 1 equation, 1 slack
Model:        20 variables, 1 constraint (0 equalities), 20 linear or quadratic nonzeros
Features:     convex; pure integer; inequality constraints only; quadratic constraints
Checked:      model equals the source; not solved in the time limit
Source:       ball_mk4_10.nl
Also in:      X3/ball_mk4_10
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=-100, integer=integer) for _ in range(20)]
    m.Equation(100*x[18]**2 - 98*x[18] + 100*x[17]**2 - 98*x[17] + 100*x[16]**2 - 98*x[16] + 100*x[15]**2 - 98*x[15]
        + 100*x[14]**2 - 98*x[14] + 100*x[13]**2 - 98*x[13] + 100*x[12]**2 - 98*x[12] + 100*x[11]**2
        - 98*x[11] + 100*x[10]**2 - 98*x[10] + 100*x[9]**2 - 98*x[9] + 100*x[8]**2 - 98*x[8] + 100*x[7]**2
        - 98*x[7] + 100*x[6]**2 - 98*x[6] + 100*x[5]**2 - 98*x[5] + 100*x[4]**2 - 98*x[4] + 100*x[3]**2
        - 98*x[3] + 100*x[2]**2 - 98*x[2] + 100*x[1]**2 - 98*x[1] + 100*x[0]**2 - 98*x[0] + 100*x[19]**2
        - 98*x[19] - 2*(x[18]*x[17]) - 2*(x[18]*x[17]) - 2*(x[16]*x[15]) - 2*(x[16]*x[15])
        - 2*(x[14]*x[13]) - 2*(x[14]*x[13]) - 2*(x[12]*x[11]) - 2*(x[12]*x[11]) - 2*(x[10]*x[9])
        - 2*(x[10]*x[9]) - 2*(x[8]*x[7]) - 2*(x[8]*x[7]) - 2*(x[6]*x[5]) - 2*(x[6]*x[5]) - 2*(x[4]*x[3])
        - 2*(x[4]*x[3]) - 2*(x[2]*x[1]) - 2*(x[2]*x[1]) - 2*(x[0]*x[19]) - 2*(x[0]*x[19]) <= -1)
    m.Minimize(19*x[0] + 18*x[1] + 17*x[2] + 16*x[3] + 15*x[4] + 14*x[5] + 13*x[6] + 12*x[7] + 11*x[8] + 10*x[9]
        + 9*x[10] + 8*x[11] + 7*x[12] + 6*x[13] + 5*x[14] + 4*x[15] + 3*x[16] + 2*x[17] + x[18] + 20*x[19])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
