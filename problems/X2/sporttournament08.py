"""sporttournament08

Set:          X2, MINLPLib
Application:  Sports Tournament
Type:         MINLP, maximize
Solver size:  30 variables (28 integer), 1 equation, 1 slack
Model:        29 variables, 1 constraint (0 equalities), 2 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; inequality constraints only; quadratic constraints
Reference:    24.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       sporttournament08.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(28)]
    x.append(m.Var(0))
    m.Equation(x[28] + 2*(x[0]*x[9]) - 4*x[0] - 2*x[9] + 2*(x[0]*x[16]) + 2*(x[0]*x[17]) + 2*(x[0]*x[19])
        + 2*(x[1]*x[3]) - 2*x[1] - 2*x[3] + 2*(x[1]*x[13]) - 4*x[13] + 2*(x[2]*x[18]) - 2*x[2]
        + 2*(x[2]*x[20]) + 2*(x[2]*x[22]) - 2*(x[2]*x[23]) + 2*(x[3]*x[4]) - 2*x[4] + 2*(x[3]*x[6])
        - 2*x[6] - 2*(x[3]*x[24]) + 2*(x[4]*x[7]) - 4*x[7] + 2*(x[5]*x[6]) + 2*x[5] - 2*(x[5]*x[22])
        - 2*(x[5]*x[24]) - 2*(x[5]*x[27]) + 2*(x[6]*x[12]) - 2*x[12] - 2*(x[6]*x[17]) + 2*(x[7]*x[8])
        - 2*x[8] + 2*(x[7]*x[11]) - 2*x[11] + 2*(x[7]*x[24]) + 2*(x[8]*x[12]) + 2*(x[9]*x[23])
        + 2*(x[9]*x[26]) - 2*(x[9]*x[27]) + 2*(x[10]*x[11]) - 2*x[10] - 2*(x[10]*x[18]) + 2*(x[10]*x[24])
        + 2*(x[10]*x[27]) + 2*(x[11]*x[13]) - 2*(x[11]*x[16]) + 2*(x[12]*x[14]) - 2*x[14]
        - 2*(x[12]*x[15]) + 2*(x[13]*x[14]) + 2*(x[13]*x[15]) + 2*(x[15]*x[16]) - 2*(x[15]*x[17])
        - 2*(x[16]*x[18]) + 2*(x[17]*x[22]) + 2*(x[18]*x[19]) - 2*(x[19]*x[20]) - 2*(x[19]*x[21])
        + 2*(x[21]*x[25]) - 2*(x[22]*x[25]) - 2*(x[25]*x[26]) + 2*(x[25]*x[27]) <= 0)
    m.Maximize(x[28])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
