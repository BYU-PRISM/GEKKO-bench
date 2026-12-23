"""autocorr_bern25-03

Set:          X2, MINLPLib
Application:  Autocorrelated Sequences
Type:         MINLP, minimize
Solver size:  27 variables (25 integer), 1 equation, 1 slack
Model:        26 variables, 1 constraint (0 equalities), 2 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; inequality constraints only; quadratic constraints
Reference:    -92.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       autocorr_bern25-03.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(25)]
    x.append(m.Var(0))
    m.Equation(8*(x[0]*x[2]) - x[25] - 4*x[0] - 8*x[2] + 8*(x[1]*x[3]) - 4*x[1] - 8*x[3] + 8*(x[2]*x[4]) - 8*x[4]
        + 8*(x[3]*x[5]) - 8*x[5] + 8*(x[4]*x[6]) - 8*x[6] + 8*(x[5]*x[7]) - 8*x[7] + 8*(x[6]*x[8])
        - 8*x[8] + 8*(x[7]*x[9]) - 8*x[9] + 8*(x[8]*x[10]) - 8*x[10] + 8*(x[9]*x[11]) - 8*x[11]
        + 8*(x[10]*x[12]) - 8*x[12] + 8*(x[11]*x[13]) - 8*x[13] + 8*(x[12]*x[14]) - 8*x[14]
        + 8*(x[13]*x[15]) - 8*x[15] + 8*(x[14]*x[16]) - 8*x[16] + 8*(x[15]*x[17]) - 8*x[17]
        + 8*(x[16]*x[18]) - 8*x[18] + 8*(x[17]*x[19]) - 8*x[19] + 8*(x[18]*x[20]) - 8*x[20]
        + 8*(x[19]*x[21]) - 8*x[21] + 8*(x[20]*x[22]) - 8*x[22] + 8*(x[21]*x[23]) - 4*x[23]
        + 8*(x[22]*x[24]) - 4*x[24] <= 0)
    m.Minimize(x[25])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
