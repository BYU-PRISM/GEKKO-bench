"""sporttournament06

Set:          X2, MINLPLib
Application:  Sports Tournament
Type:         MINLP, maximize
Solver size:  17 variables (15 integer), 1 equation, 1 slack
Model:        16 variables, 1 constraint (0 equalities), 2 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; inequality constraints only; quadratic constraints
Reference:    12.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       sporttournament06.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(15)]
    x.append(m.Var(0))
    m.Equation(x[15] + 2*(x[0]*x[2]) - 2*x[0] + 2*x[2] + 2*(x[0]*x[6]) - 2*x[6] + 2*(x[1]*x[4]) - 2*x[1] - 2*x[4]
        + 2*(x[1]*x[9]) - 4*x[9] - 2*(x[2]*x[3]) + 2*x[3] - 2*(x[2]*x[11]) - 2*(x[2]*x[13])
        - 2*(x[3]*x[4]) + 2*(x[3]*x[8]) - 2*x[8] - 2*(x[3]*x[14]) + 2*(x[4]*x[5]) - 2*x[5] + 2*(x[4]*x[7])
        - 2*x[7] + 2*(x[5]*x[8]) - 2*(x[6]*x[7]) + 2*(x[6]*x[11]) + 2*(x[6]*x[12]) + 2*(x[7]*x[9])
        + 2*(x[7]*x[14]) + 2*(x[8]*x[10]) - 2*x[10] - 2*(x[8]*x[11]) + 2*(x[9]*x[10]) + 2*(x[9]*x[11])
        - 2*(x[12]*x[14]) + 2*(x[13]*x[14]) <= 0)
    m.Maximize(x[15])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
