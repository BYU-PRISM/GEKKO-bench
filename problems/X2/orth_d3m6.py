"""orth_d3m6

Set:          X2, MINLPLib
Application:  Geometry
Type:         NLP, minimize
Solver size:  70 variables (0 integer), 62 equations, 45 slacks
Model:        25 variables, 62 constraints (17 equalities), 59 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; nonlinear constraints
Reference:    0.7071067812, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       orth_d3m6.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=-1, ub=1) for _ in range(18)]
    x += [m.Var(0, lb=0, ub=1) for _ in range(7)]
    m.Equation(x[0]**2 + x[1]**2 + x[2]**2 == 1)
    m.Equation(x[4]**2 + x[9]**2 + x[3]**2 == 1)
    m.Equation(x[5]**2 + x[10]**2 + x[11]**2 == 1)
    m.Equation(x[6]**2 + x[12]**2 + x[13]**2 == 1)
    m.Equation(x[7]**2 + x[14]**2 + x[15]**2 == 1)
    m.Equation(x[8]**2 + x[16]**2 + x[17]**2 == 1)
    m.Equation(x[0]**2*x[18] + x[4]**2*x[19] + x[5]**2*x[20] + x[6]**2*x[21] + x[7]**2*x[22] + x[8]**2*x[23] == 1)
    m.Equation(x[18]*x[0]*x[1] + x[19]*x[4]*x[9] + x[20]*x[5]*x[10] + x[21]*x[6]*x[12] + x[22]*x[7]*x[14]
        + x[23]*x[8]*x[16] == 0)
    m.Equation(x[18]*x[0]*x[2] + x[19]*x[4]*x[3] + x[20]*x[5]*x[11] + x[21]*x[6]*x[13] + x[22]*x[7]*x[15]
        + x[23]*x[8]*x[17] == 0)
    m.Equation(x[1]**2*x[18] + x[9]**2*x[19] + x[10]**2*x[20] + x[12]**2*x[21] + x[14]**2*x[22] + x[16]**2*x[23] == 1)
    m.Equation(x[18]*x[1]*x[2] + x[19]*x[9]*x[3] + x[20]*x[10]*x[11] + x[21]*x[12]*x[13] + x[22]*x[14]*x[15]
        + x[23]*x[16]*x[17] == 0)
    m.Equation(x[2]**2*x[18] + x[3]**2*x[19] + x[11]**2*x[20] + x[13]**2*x[21] + x[15]**2*x[22] + x[17]**2*x[23] == 1)
    m.Equation(x[4]*x[10]*x[2] - x[24] - x[5]*x[9]*x[2] + x[5]*x[1]*x[3] - x[0]*x[10]*x[3] - x[4]*x[1]*x[11]
        + x[0]*x[9]*x[11] <= 0)
    m.Equation(x[5]*x[9]*x[2] - x[24] - x[4]*x[10]*x[2] - x[5]*x[1]*x[3] + x[0]*x[10]*x[3] + x[4]*x[1]*x[11]
        - x[0]*x[9]*x[11] <= 0)
    m.Equation(x[4]*x[12]*x[2] - x[24] - x[6]*x[9]*x[2] + x[6]*x[1]*x[3] - x[0]*x[12]*x[3] - x[4]*x[1]*x[13]
        + x[0]*x[9]*x[13] <= 0)
    m.Equation(x[6]*x[9]*x[2] - x[24] - x[4]*x[12]*x[2] - x[6]*x[1]*x[3] + x[0]*x[12]*x[3] + x[4]*x[1]*x[13]
        - x[0]*x[9]*x[13] <= 0)
    m.Equation(x[4]*x[14]*x[2] - x[24] - x[7]*x[9]*x[2] + x[7]*x[1]*x[3] - x[0]*x[14]*x[3] - x[4]*x[1]*x[15]
        + x[0]*x[9]*x[15] <= 0)
    m.Equation(x[7]*x[9]*x[2] - x[24] - x[4]*x[14]*x[2] - x[7]*x[1]*x[3] + x[0]*x[14]*x[3] + x[4]*x[1]*x[15]
        - x[0]*x[9]*x[15] <= 0)
    m.Equation(x[4]*x[16]*x[2] - x[24] - x[8]*x[9]*x[2] + x[8]*x[1]*x[3] - x[0]*x[16]*x[3] - x[4]*x[1]*x[17]
        + x[0]*x[9]*x[17] <= 0)
    m.Equation(x[8]*x[9]*x[2] - x[24] - x[4]*x[16]*x[2] - x[8]*x[1]*x[3] + x[0]*x[16]*x[3] + x[4]*x[1]*x[17]
        - x[0]*x[9]*x[17] <= 0)
    m.Equation(x[5]*x[12]*x[2] - x[24] - x[6]*x[10]*x[2] + x[6]*x[1]*x[11] - x[0]*x[12]*x[11] - x[5]*x[1]*x[13]
        + x[0]*x[10]*x[13] <= 0)
    m.Equation(x[6]*x[10]*x[2] - x[24] - x[5]*x[12]*x[2] - x[6]*x[1]*x[11] + x[0]*x[12]*x[11] + x[5]*x[1]*x[13]
        - x[0]*x[10]*x[13] <= 0)
    m.Equation(x[5]*x[14]*x[2] - x[24] - x[7]*x[10]*x[2] + x[7]*x[1]*x[11] - x[0]*x[14]*x[11] - x[5]*x[1]*x[15]
        + x[0]*x[10]*x[15] <= 0)
    m.Equation(x[7]*x[10]*x[2] - x[24] - x[5]*x[14]*x[2] - x[7]*x[1]*x[11] + x[0]*x[14]*x[11] + x[5]*x[1]*x[15]
        - x[0]*x[10]*x[15] <= 0)
    m.Equation(x[5]*x[16]*x[2] - x[24] - x[8]*x[10]*x[2] + x[8]*x[1]*x[11] - x[0]*x[16]*x[11] - x[5]*x[1]*x[17]
        + x[0]*x[10]*x[17] <= 0)
    m.Equation(x[8]*x[10]*x[2] - x[24] - x[5]*x[16]*x[2] - x[8]*x[1]*x[11] + x[0]*x[16]*x[11] + x[5]*x[1]*x[17]
        - x[0]*x[10]*x[17] <= 0)
    m.Equation(x[6]*x[14]*x[2] - x[24] - x[7]*x[12]*x[2] + x[7]*x[1]*x[13] - x[0]*x[14]*x[13] - x[6]*x[1]*x[15]
        + x[0]*x[12]*x[15] <= 0)
    m.Equation(x[7]*x[12]*x[2] - x[24] - x[6]*x[14]*x[2] - x[7]*x[1]*x[13] + x[0]*x[14]*x[13] + x[6]*x[1]*x[15]
        - x[0]*x[12]*x[15] <= 0)
    m.Equation(x[6]*x[16]*x[2] - x[24] - x[8]*x[12]*x[2] + x[8]*x[1]*x[13] - x[0]*x[16]*x[13] - x[6]*x[1]*x[17]
        + x[0]*x[12]*x[17] <= 0)
    m.Equation(x[8]*x[12]*x[2] - x[24] - x[6]*x[16]*x[2] - x[8]*x[1]*x[13] + x[0]*x[16]*x[13] + x[6]*x[1]*x[17]
        - x[0]*x[12]*x[17] <= 0)
    m.Equation(x[7]*x[16]*x[2] - x[24] - x[8]*x[14]*x[2] + x[8]*x[1]*x[15] - x[0]*x[16]*x[15] - x[7]*x[1]*x[17]
        + x[0]*x[14]*x[17] <= 0)
    m.Equation(x[8]*x[14]*x[2] - x[24] - x[7]*x[16]*x[2] - x[8]*x[1]*x[15] + x[0]*x[16]*x[15] + x[7]*x[1]*x[17]
        - x[0]*x[14]*x[17] <= 0)
    m.Equation(x[5]*x[12]*x[3] - x[24] - x[6]*x[10]*x[3] + x[6]*x[9]*x[11] - x[4]*x[12]*x[11] - x[5]*x[9]*x[13]
        + x[4]*x[10]*x[13] <= 0)
    m.Equation(x[6]*x[10]*x[3] - x[24] - x[5]*x[12]*x[3] - x[6]*x[9]*x[11] + x[4]*x[12]*x[11] + x[5]*x[9]*x[13]
        - x[4]*x[10]*x[13] <= 0)
    m.Equation(x[5]*x[14]*x[3] - x[24] - x[7]*x[10]*x[3] + x[7]*x[9]*x[11] - x[4]*x[14]*x[11] - x[5]*x[9]*x[15]
        + x[4]*x[10]*x[15] <= 0)
    m.Equation(x[7]*x[10]*x[3] - x[24] - x[5]*x[14]*x[3] - x[7]*x[9]*x[11] + x[4]*x[14]*x[11] + x[5]*x[9]*x[15]
        - x[4]*x[10]*x[15] <= 0)
    m.Equation(x[5]*x[16]*x[3] - x[24] - x[8]*x[10]*x[3] + x[8]*x[9]*x[11] - x[4]*x[16]*x[11] - x[5]*x[9]*x[17]
        + x[4]*x[10]*x[17] <= 0)
    m.Equation(x[8]*x[10]*x[3] - x[24] - x[5]*x[16]*x[3] - x[8]*x[9]*x[11] + x[4]*x[16]*x[11] + x[5]*x[9]*x[17]
        - x[4]*x[10]*x[17] <= 0)
    m.Equation(x[6]*x[14]*x[3] - x[24] - x[7]*x[12]*x[3] + x[7]*x[9]*x[13] - x[4]*x[14]*x[13] - x[6]*x[9]*x[15]
        + x[4]*x[12]*x[15] <= 0)
    m.Equation(x[7]*x[12]*x[3] - x[24] - x[6]*x[14]*x[3] - x[7]*x[9]*x[13] + x[4]*x[14]*x[13] + x[6]*x[9]*x[15]
        - x[4]*x[12]*x[15] <= 0)
    m.Equation(x[6]*x[16]*x[3] - x[24] - x[8]*x[12]*x[3] + x[8]*x[9]*x[13] - x[4]*x[16]*x[13] - x[6]*x[9]*x[17]
        + x[4]*x[12]*x[17] <= 0)
    m.Equation(x[8]*x[12]*x[3] - x[24] - x[6]*x[16]*x[3] - x[8]*x[9]*x[13] + x[4]*x[16]*x[13] + x[6]*x[9]*x[17]
        - x[4]*x[12]*x[17] <= 0)
    m.Equation(x[7]*x[16]*x[3] - x[24] - x[8]*x[14]*x[3] + x[8]*x[9]*x[15] - x[4]*x[16]*x[15] - x[7]*x[9]*x[17]
        + x[4]*x[14]*x[17] <= 0)
    m.Equation(x[8]*x[14]*x[3] - x[24] - x[7]*x[16]*x[3] - x[8]*x[9]*x[15] + x[4]*x[16]*x[15] + x[7]*x[9]*x[17]
        - x[4]*x[14]*x[17] <= 0)
    m.Equation(x[6]*x[14]*x[11] - x[24] - x[7]*x[12]*x[11] + x[7]*x[10]*x[13] - x[5]*x[14]*x[13] - x[6]*x[10]*x[15]
        + x[5]*x[12]*x[15] <= 0)
    m.Equation(x[7]*x[12]*x[11] - x[24] - x[6]*x[14]*x[11] - x[7]*x[10]*x[13] + x[5]*x[14]*x[13] + x[6]*x[10]*x[15]
        - x[5]*x[12]*x[15] <= 0)
    m.Equation(x[6]*x[16]*x[11] - x[24] - x[8]*x[12]*x[11] + x[8]*x[10]*x[13] - x[5]*x[16]*x[13] - x[6]*x[10]*x[17]
        + x[5]*x[12]*x[17] <= 0)
    m.Equation(x[8]*x[12]*x[11] - x[24] - x[6]*x[16]*x[11] - x[8]*x[10]*x[13] + x[5]*x[16]*x[13] + x[6]*x[10]*x[17]
        - x[5]*x[12]*x[17] <= 0)
    m.Equation(x[7]*x[16]*x[11] - x[24] - x[8]*x[14]*x[11] + x[8]*x[10]*x[15] - x[5]*x[16]*x[15] - x[7]*x[10]*x[17]
        + x[5]*x[14]*x[17] <= 0)
    m.Equation(x[8]*x[14]*x[11] - x[24] - x[7]*x[16]*x[11] - x[8]*x[10]*x[15] + x[5]*x[16]*x[15] + x[7]*x[10]*x[17]
        - x[5]*x[14]*x[17] <= 0)
    m.Equation(x[7]*x[16]*x[13] - x[24] - x[8]*x[14]*x[13] + x[8]*x[12]*x[15] - x[6]*x[16]*x[15] - x[7]*x[12]*x[17]
        + x[6]*x[14]*x[17] <= 0)
    m.Equation(x[8]*x[14]*x[13] - x[24] - x[7]*x[16]*x[13] - x[8]*x[12]*x[15] + x[6]*x[16]*x[15] + x[7]*x[12]*x[17]
        - x[6]*x[14]*x[17] <= 0)
    m.Equation(x[0] == 1)
    m.Equation(x[1] == 0)
    m.Equation(x[2] == 0)
    m.Equation(x[3] == 0)
    m.Equation(x[4] >= 0)
    m.Equation(x[5] - x[6] >= 0)
    m.Equation(x[6] - x[7] >= 0)
    m.Equation(x[7] - x[8] >= 0)
    m.Equation(x[8] >= 0)
    m.Equation(x[18] + x[19] + x[20] + x[21] + x[22] + x[23] == 3)
    m.Minimize(x[24])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
