"""ball_mk2_30

Set:          X2, MINLPLib
Application:  Geometry
Type:         MINLP, minimize
Solver size:  31 variables (30 integer), 1 equation, 1 slack
Model:        30 variables, 1 constraint (0 equalities), 30 linear or quadratic nonzeros
Features:     convex; pure integer; inequality constraints only; quadratic constraints
Reference:    0.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ball_mk2_30.nl
Also in:      X1/ball_mk2_30, X3/ball_mk2_30
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=-1, ub=1, integer=integer) for _ in range(30)]
    m.Equation(x[28]**2 - 0.99582461641931*x[28] + x[27]**2 - 0.99582461641931*x[27] + x[26]**2
        - 0.99582461641931*x[26] + x[25]**2 - 0.99582461641931*x[25] + x[24]**2 - 0.99582461641931*x[24]
        + x[23]**2 - 0.99582461641931*x[23] + x[22]**2 - 0.99582461641931*x[22] + x[21]**2
        - 0.99582461641931*x[21] + x[20]**2 - 0.99582461641931*x[20] + x[19]**2 - 0.99582461641931*x[19]
        + x[18]**2 - 0.99582461641931*x[18] + x[17]**2 - 0.99582461641931*x[17] + x[16]**2
        - 0.99582461641931*x[16] + x[15]**2 - 0.99582461641931*x[15] + x[14]**2 - 0.99582461641931*x[14]
        + x[13]**2 - 0.99582461641931*x[13] + x[12]**2 - 0.99582461641931*x[12] + x[11]**2
        - 0.99582461641931*x[11] + x[10]**2 - 0.99582461641931*x[10] + x[9]**2 - 0.99582461641931*x[9]
        + x[8]**2 - 0.99582461641931*x[8] + x[7]**2 - 0.99582461641931*x[7] + x[6]**2
        - 0.99582461641931*x[6] + x[5]**2 - 0.99582461641931*x[5] + x[4]**2 - 0.99582461641931*x[4]
        + x[3]**2 - 0.99582461641931*x[3] + x[2]**2 - 0.99582461641931*x[2] + x[1]**2
        - 0.99582461641931*x[1] + x[0]**2 - 0.99582461641931*x[0] + x[29]**2 - 0.99582461641931*x[29] <= 0)
    m.Minimize(-x[0] - x[1] - x[2] - x[3] - x[4] - x[5] - x[6] - x[7] - x[8] - x[9] - x[10] - x[11] - x[12] - x[13]
        - x[14] - x[15] - x[16] - x[17] - x[18] - x[19] - x[20] - x[21] - x[22] - x[23] - x[24] - x[25]
        - x[26] - x[27] - x[28] - x[29])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
