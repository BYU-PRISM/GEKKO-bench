"""nvs09

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  10 variables (10 integer), 0 equations, 0 slacks
Model:        10 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; pure integer; bounds only; functions: log powers
Reference:    -43.13433692, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       nvs09.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(5, lb=3, ub=9, integer=integer) for _ in range(10)]
    m.Minimize(m.log(x[0] - 2)**2 + m.log(10 - x[0])**2 + m.log(x[1] - 2)**2 + m.log(10 - x[1])**2
        + m.log(x[2] - 2)**2 + m.log(10 - x[2])**2 + m.log(x[3] - 2)**2 + m.log(10 - x[3])**2
        + m.log(x[4] - 2)**2 + m.log(10 - x[4])**2 + m.log(x[5] - 2)**2 + m.log(10 - x[5])**2
        + m.log(x[6] - 2)**2 + m.log(10 - x[6])**2 + m.log(x[7] - 2)**2 + m.log(10 - x[7])**2
        + m.log(x[8] - 2)**2 + m.log(10 - x[8])**2 + m.log(x[9] - 2)**2 + m.log(10 - x[9])**2
        - (x[0]*x[1]*x[2]*x[3]*x[4]*x[5]*x[6]*x[7]*x[8]*x[9])**0.2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
