"""ball_mk4_15

Set:          X2, MINLPLib
Application:  Geometry
Type:         MINLP, minimize
Solver size:  31 variables (30 integer), 1 equation, 1 slack
Model:        30 variables, 1 constraint (0 equalities), 30 linear or quadratic nonzeros
Features:     convex; pure integer; inequality constraints only; quadratic constraints
Checked:      model equals the source; not solved in the time limit
Source:       ball_mk4_15.nl
Also in:      X3/ball_mk4_15
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=-100, integer=integer) for _ in range(30)]
    t0 = m.Intermediate(100*x[28]**2 - 98*x[28] + 100*x[27]**2 - 98*x[27] + 100*x[26]**2 - 98*x[26] + 100*x[25]**2 - 98*x[25]
        + 100*x[24]**2 - 98*x[24] + 100*x[23]**2 - 98*x[23] + 100*x[22]**2 - 98*x[22] + 100*x[21]**2
        - 98*x[21] + 100*x[20]**2 - 98*x[20] + 100*x[19]**2 - 98*x[19] + 100*x[18]**2 - 98*x[18]
        + 100*x[17]**2 - 98*x[17] + 100*x[16]**2 - 98*x[16] + 100*x[15]**2 - 98*x[15] + 100*x[14]**2
        - 98*x[14] + 100*x[13]**2 - 98*x[13] + 100*x[12]**2 - 98*x[12] + 100*x[11]**2 - 98*x[11]
        + 100*x[10]**2 - 98*x[10] + 100*x[9]**2 - 98*x[9] + 100*x[8]**2 - 98*x[8] + 100*x[7]**2 - 98*x[7]
        + 100*x[6]**2 - 98*x[6] + 100*x[5]**2 - 98*x[5] + 100*x[4]**2 - 98*x[4] + 100*x[3]**2 - 98*x[3]
        + 100*x[2]**2 - 98*x[2] + 100*x[1]**2 - 98*x[1] + 100*x[0]**2 - 98*x[0] + 100*x[29]**2 - 98*x[29]
        - 2*(x[28]*x[27]) - 2*(x[28]*x[27]) - 2*(x[26]*x[25]) - 2*(x[26]*x[25]) - 2*(x[24]*x[23])
        - 2*(x[24]*x[23]) - 2*(x[22]*x[21]) - 2*(x[22]*x[21]) - 2*(x[20]*x[19]) - 2*(x[20]*x[19])
        - 2*(x[18]*x[17]) - 2*(x[18]*x[17]) - 2*(x[16]*x[15]) - 2*(x[16]*x[15]) - 2*(x[14]*x[13])
        - 2*(x[14]*x[13]) - 2*(x[12]*x[11]) - 2*(x[12]*x[11]) - 2*(x[10]*x[9]) - 2*(x[10]*x[9]))
    t1 = m.Intermediate(-(2*(x[8]*x[7])) - 2*(x[8]*x[7]) - 2*(x[6]*x[5]) - 2*(x[6]*x[5]) - 2*(x[4]*x[3]) - 2*(x[4]*x[3])
        - 2*(x[2]*x[1]) - 2*(x[2]*x[1]) - 2*(x[0]*x[29]) - 2*(x[0]*x[29]))
    m.Equation(t0 + t1 <= -1)
    m.Minimize(29*x[0] + 28*x[1] + 27*x[2] + 26*x[3] + 25*x[4] + 24*x[5] + 23*x[6] + 22*x[7] + 21*x[8] + 20*x[9]
        + 19*x[10] + 18*x[11] + 17*x[12] + 16*x[13] + 15*x[14] + 14*x[15] + 13*x[16] + 12*x[17] + 11*x[18]
        + 10*x[19] + 9*x[20] + 8*x[21] + 7*x[22] + 6*x[23] + 5*x[24] + 4*x[25] + 3*x[26] + 2*x[27] + x[28]
        + 30*x[29])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
