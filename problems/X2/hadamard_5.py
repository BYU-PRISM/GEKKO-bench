"""hadamard_5

Set:          X2, MINLPLib
Application:  Linear Algebra
Type:         MINLP, maximize
Solver size:  27 variables (25 integer), 1 equation, 1 slack
Model:        26 variables, 1 constraint (0 equalities), 2 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; inequality constraints only; nonlinear constraints
Reference:    5.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       hadamard_5.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(25)]
    x.append(m.Var(0))
    t0 = m.Intermediate(x[0]*x[6]*x[12]*x[18]*x[24] - x[25] - x[0]*x[6]*x[12]*x[19]*x[23] + x[0]*x[6]*x[14]*x[17]*x[23]
        - x[0]*x[9]*x[11]*x[17]*x[23] + x[4]*x[5]*x[11]*x[17]*x[23] - x[4]*x[5]*x[11]*x[18]*x[22]
        + x[0]*x[9]*x[11]*x[18]*x[22] - x[0]*x[6]*x[14]*x[18]*x[22] + x[0]*x[6]*x[13]*x[19]*x[22]
        - x[0]*x[6]*x[13]*x[17]*x[24] + x[0]*x[8]*x[11]*x[17]*x[24] - x[0]*x[8]*x[11]*x[19]*x[22]
        + x[0]*x[8]*x[14]*x[16]*x[22] - x[0]*x[9]*x[13]*x[16]*x[22] + x[4]*x[5]*x[13]*x[16]*x[22]
        - x[4]*x[8]*x[10]*x[16]*x[22] + x[3]*x[9]*x[10]*x[16]*x[22] - x[3]*x[5]*x[14]*x[16]*x[22]
        + x[3]*x[5]*x[11]*x[19]*x[22] - x[3]*x[5]*x[11]*x[17]*x[24] + x[3]*x[5]*x[12]*x[16]*x[24]
        - x[3]*x[5]*x[12]*x[19]*x[21] + x[3]*x[5]*x[14]*x[17]*x[21] - x[3]*x[9]*x[10]*x[17]*x[21]
        + x[4]*x[8]*x[10]*x[17]*x[21] - x[4]*x[5]*x[13]*x[17]*x[21] + x[0]*x[9]*x[13]*x[17]*x[21]
        - x[0]*x[8]*x[14]*x[17]*x[21] + x[0]*x[8]*x[12]*x[19]*x[21] - x[0]*x[8]*x[12]*x[16]*x[24]
        + x[0]*x[7]*x[13]*x[16]*x[24] - x[0]*x[7]*x[13]*x[19]*x[21] + x[0]*x[7]*x[14]*x[18]*x[21]
        - x[0]*x[9]*x[12]*x[18]*x[21] + x[4]*x[5]*x[12]*x[18]*x[21] - x[4]*x[5]*x[12]*x[16]*x[23]
        + x[0]*x[9]*x[12]*x[16]*x[23] - x[0]*x[7]*x[14]*x[16]*x[23] + x[0]*x[7]*x[11]*x[19]*x[23]
        - x[0]*x[7]*x[11]*x[18]*x[24] + x[2]*x[5]*x[11]*x[18]*x[24] - x[2]*x[5]*x[11]*x[19]*x[23]
        + x[2]*x[5]*x[14]*x[16]*x[23] - x[2]*x[9]*x[10]*x[16]*x[23] + x[4]*x[7]*x[10]*x[16]*x[23]
        - x[4]*x[7]*x[10]*x[18]*x[21] + x[2]*x[9]*x[10]*x[18]*x[21] - x[2]*x[5]*x[14]*x[18]*x[21]
        + x[2]*x[5]*x[13]*x[19]*x[21] - x[2]*x[5]*x[13]*x[16]*x[24] + x[2]*x[8]*x[10]*x[16]*x[24]
        - x[2]*x[8]*x[10]*x[19]*x[21] + x[2]*x[8]*x[14]*x[15]*x[21] - x[2]*x[9]*x[13]*x[15]*x[21]
        + x[4]*x[7]*x[13]*x[15]*x[21] - x[4]*x[8]*x[12]*x[15]*x[21] + x[3]*x[9]*x[12]*x[15]*x[21]
        - x[3]*x[7]*x[14]*x[15]*x[21] + x[3]*x[7]*x[10]*x[19]*x[21] - x[3]*x[7]*x[10]*x[16]*x[24]
        + x[3]*x[7]*x[11]*x[15]*x[24] - x[3]*x[7]*x[11]*x[19]*x[20] + x[3]*x[7]*x[14]*x[16]*x[20]
        - x[3]*x[9]*x[12]*x[16]*x[20] + x[4]*x[8]*x[12]*x[16]*x[20] - x[4]*x[7]*x[13]*x[16]*x[20]
        + x[2]*x[9]*x[13]*x[16]*x[20] - x[2]*x[8]*x[14]*x[16]*x[20] + x[2]*x[8]*x[11]*x[19]*x[20]
        - x[2]*x[8]*x[11]*x[15]*x[24] + x[2]*x[6]*x[13]*x[15]*x[24] - x[2]*x[6]*x[13]*x[19]*x[20]
        + x[2]*x[6]*x[14]*x[18]*x[20] - x[2]*x[9]*x[11]*x[18]*x[20] + x[4]*x[7]*x[11]*x[18]*x[20]
        - x[4]*x[7]*x[11]*x[15]*x[23] + x[2]*x[9]*x[11]*x[15]*x[23] - x[2]*x[6]*x[14]*x[15]*x[23]
        + x[2]*x[6]*x[10]*x[19]*x[23])
    t1 = m.Intermediate(x[1]*x[7]*x[10]*x[18]*x[24] - x[2]*x[6]*x[10]*x[18]*x[24] - x[1]*x[7]*x[10]*x[19]*x[23]
        + x[1]*x[7]*x[14]*x[15]*x[23] - x[1]*x[9]*x[12]*x[15]*x[23] + x[4]*x[6]*x[12]*x[15]*x[23]
        - x[4]*x[6]*x[12]*x[18]*x[20] + x[1]*x[9]*x[12]*x[18]*x[20] - x[1]*x[7]*x[14]*x[18]*x[20]
        + x[1]*x[7]*x[13]*x[19]*x[20] - x[1]*x[7]*x[13]*x[15]*x[24] + x[1]*x[8]*x[12]*x[15]*x[24]
        - x[1]*x[8]*x[12]*x[19]*x[20] + x[1]*x[8]*x[14]*x[17]*x[20] - x[1]*x[9]*x[13]*x[17]*x[20]
        + x[4]*x[6]*x[13]*x[17]*x[20] - x[4]*x[8]*x[11]*x[17]*x[20] + x[3]*x[9]*x[11]*x[17]*x[20]
        - x[3]*x[6]*x[14]*x[17]*x[20] + x[3]*x[6]*x[12]*x[19]*x[20] - x[3]*x[6]*x[12]*x[15]*x[24]
        + x[3]*x[6]*x[10]*x[17]*x[24] - x[3]*x[6]*x[10]*x[19]*x[22] + x[3]*x[6]*x[14]*x[15]*x[22]
        - x[3]*x[9]*x[11]*x[15]*x[22] + x[4]*x[8]*x[11]*x[15]*x[22] - x[4]*x[6]*x[13]*x[15]*x[22]
        + x[1]*x[9]*x[13]*x[15]*x[22] - x[1]*x[8]*x[14]*x[15]*x[22] + x[1]*x[8]*x[10]*x[19]*x[22]
        - x[1]*x[8]*x[10]*x[17]*x[24] + x[1]*x[5]*x[13]*x[17]*x[24] - x[1]*x[5]*x[13]*x[19]*x[22]
        + x[1]*x[5]*x[14]*x[18]*x[22] - x[1]*x[9]*x[10]*x[18]*x[22] + x[4]*x[6]*x[10]*x[18]*x[22]
        - x[4]*x[6]*x[10]*x[17]*x[23] + x[1]*x[9]*x[10]*x[17]*x[23] - x[1]*x[5]*x[14]*x[17]*x[23]
        + x[1]*x[5]*x[12]*x[19]*x[23] - x[1]*x[5]*x[12]*x[18]*x[24])
    m.Equation(t0 + t1 >= 0)
    m.Maximize(x[25])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
