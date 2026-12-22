"""nvs12

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  8 variables (4 integer), 4 equations, 4 slacks
Model:        4 variables, 4 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convex; pure integer; inequality constraints only; quadratic constraints
Reference:    -481.2, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       nvs12.nl
Also in:      X1/nvs12, X3/nvs12
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=0, ub=200, integer=integer) for _ in range(4)]
    m.Equation(-(9*x[0]**2) - 10*(x[0]*x[1]) - 8*x[1]**2 - 5*x[2]**2 - 6*(x[2]*x[0]) - 10*(x[2]*x[1]) - 7*x[3]**2
        - 10*(x[3]*x[0]) - 6*(x[3]*x[1]) - 2*(x[3]*x[2]) >= -1100)
    m.Equation(2*(x[3]*x[0]) - 6*x[0]**2 - 8*(x[0]*x[1]) - 6*x[1]**2 - 4*x[2]**2 - 2*(x[2]*x[0]) - 2*(x[2]*x[1])
        - 8*x[3]**2 + 10*(x[3]*x[1]) >= -440)
    m.Equation(2*(x[1]*x[0]) - 9*x[0]**2 - 6*x[1]**2 - 8*x[2]**2 + 2*(x[2]*x[1]) - 6*x[3]**2 + 4*(x[3]*x[0])
        + 4*(x[3]*x[1]) - 2*(x[3]*x[2]) >= -310)
    m.Equation(6*(x[3]*x[0]) - 8*x[0]**2 - 4*x[1]**2 - 9*x[2]**2 - 7*x[3]**2 - 2*(x[1]*x[0]) - 2*(x[2]*x[0])
        - 4*(x[2]*x[1]) + 2*(x[3]*x[1]) - 2*(x[3]*x[2]) >= -460)
    m.Minimize(7*x[0]**2 + 6*x[1]**2 - 20*x[0] - 93.2*x[1] + 8*x[2]**2 - 6*(x[2]*x[0]) + 4*(x[2]*x[1]) - 67.2*x[2]
        + 6*x[3]**2 + 2*(x[3]*x[0]) + 2*(x[3]*x[2]) - 36.6*x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
