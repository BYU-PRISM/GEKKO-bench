"""prob03

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  3 variables (2 integer), 1 equation, 1 slack
Model:        2 variables, 1 constraint (0 equalities), 2 linear or quadratic nonzeros
Features:     nonconvex; pure integer; inequality constraints only; quadratic constraints
Reference:    10.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       prob03.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=1, ub=5, integer=integer) for _ in range(2)]
    m.Equation(-(x[0]*x[1]) <= -3.5)
    m.Minimize(3*x[0] + 2*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
