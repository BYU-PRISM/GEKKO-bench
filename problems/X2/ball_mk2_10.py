"""ball_mk2_10

Set:          X2, MINLPLib
Application:  Geometry
Type:         MINLP, minimize
Solver size:  11 variables (10 integer), 1 equation, 1 slack
Model:        10 variables, 1 constraint (0 equalities), 10 linear or quadratic nonzeros
Features:     convex; pure integer; inequality constraints only; quadratic constraints
Reference:    0.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ball_mk2_10.nl
Also in:      X1/ball_mk2_10, X3/ball_mk2_10
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=-1, ub=1, integer=integer) for _ in range(10)]
    m.Equation(x[8]**2 - 0.987420882906575*x[8] + x[7]**2 - 0.987420882906575*x[7] + x[6]**2 - 0.987420882906575*x[6]
        + x[5]**2 - 0.987420882906575*x[5] + x[4]**2 - 0.987420882906575*x[4] + x[3]**2
        - 0.987420882906575*x[3] + x[2]**2 - 0.987420882906575*x[2] + x[1]**2 - 0.987420882906575*x[1]
        + x[0]**2 - 0.987420882906575*x[0] + x[9]**2 - 0.987420882906575*x[9] <= 0)
    m.Minimize(-x[0] - x[1] - x[2] - x[3] - x[4] - x[5] - x[6] - x[7] - x[8] - x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
