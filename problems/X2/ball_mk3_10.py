"""ball_mk3_10

Set:          X2, MINLPLib
Application:  Geometry
Type:         MINLP, minimize
Solver size:  11 variables (10 integer), 1 equation, 1 slack
Model:        10 variables, 1 constraint (0 equalities), 10 linear or quadratic nonzeros
Features:     infeasible; convex; pure integer; inequality constraints only; quadratic constraints
Reference:    infeasible (SCIP on the source file)
Checked:      model equals the source; not solved in the time limit
Source:       ball_mk3_10.nl
Also in:      X3/ball_mk3_10
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=-1, ub=2, integer=integer) for _ in range(10)]
    m.Equation(0.116545517321418*x[8]**2 - 0.116545517321418*x[8] + 0.048698282657444*x[7]**2 - 0.048698282657444*x[7]
        + 0.167136633802493*x[6]**2 - 0.167136633802493*x[6] + 0.172842180379538*x[5]**2
        - 0.172842180379538*x[5] + 0.0350835273588374*x[4]**2 - 0.0350835273588374*x[4]
        + 0.133517550184507*x[3]**2 - 0.133517550184507*x[3] + 0.107213563760389*x[2]**2
        - 0.107213563760389*x[2] + 0.0605518448846168*x[1]**2 - 0.0605518448846168*x[1]
        + 0.0745422678604453*x[0]**2 - 0.0745422678604453*x[0] + 0.0838686317903121*x[9]**2
        - 0.0838686317903121*x[9] <= -9.9999999999989e-05)
    m.Minimize(-x[0] - x[1] - x[2] - x[3] - x[4] - x[5] - x[6] - x[7] - x[8] - x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
