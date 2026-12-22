"""pointpack10

Set:          X2, MINLPLib
Application:  Geometry
Type:         NLP, maximize
Solver size:  76 variables (0 integer), 55 equations, 55 slacks
Model:        21 variables, 55 constraints (0 equalities), 66 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; quadratic constraints
Reference:    0.1774764542, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       pointpack10.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.5, lb=0.5, ub=1) for _ in range(5)]
    x += [m.Var(0, lb=0, ub=1) for _ in range(15)]
    x.append(m.Var(0))
    m.Equation(x[20] + 2*(x[0]*x[1]) - x[0]*x[0] - x[1]*x[1] - x[10]*x[10] + 2*(x[10]*x[11]) - x[11]*x[11] <= 0)
    m.Equation(x[20] + 2*(x[0]*x[2]) - x[0]*x[0] - x[2]*x[2] - x[10]*x[10] + 2*(x[10]*x[12]) - x[12]*x[12] <= 0)
    m.Equation(x[20] + 2*(x[0]*x[3]) - x[0]*x[0] - x[3]*x[3] - x[10]*x[10] + 2*(x[10]*x[13]) - x[13]*x[13] <= 0)
    m.Equation(x[20] + 2*(x[0]*x[4]) - x[0]*x[0] - x[4]*x[4] - x[10]*x[10] + 2*(x[10]*x[14]) - x[14]*x[14] <= 0)
    m.Equation(x[20] + 2*(x[0]*x[5]) - x[0]*x[0] - x[5]*x[5] - x[10]*x[10] + 2*(x[10]*x[15]) - x[15]*x[15] <= 0)
    m.Equation(x[20] + 2*(x[0]*x[6]) - x[0]*x[0] - x[6]*x[6] - x[10]*x[10] + 2*(x[10]*x[16]) - x[16]*x[16] <= 0)
    m.Equation(x[20] + 2*(x[0]*x[7]) - x[0]*x[0] - x[7]*x[7] - x[10]*x[10] + 2*(x[10]*x[17]) - x[17]*x[17] <= 0)
    m.Equation(x[20] + 2*(x[0]*x[8]) - x[0]*x[0] - x[8]*x[8] - x[10]*x[10] + 2*(x[10]*x[18]) - x[18]*x[18] <= 0)
    m.Equation(x[20] + 2*(x[0]*x[9]) - x[0]*x[0] - x[9]*x[9] - x[10]*x[10] + 2*(x[10]*x[19]) - x[19]*x[19] <= 0)
    m.Equation(x[20] + 2*(x[1]*x[2]) - x[1]*x[1] - x[2]*x[2] - x[11]*x[11] + 2*(x[11]*x[12]) - x[12]*x[12] <= 0)
    m.Equation(x[20] + 2*(x[1]*x[3]) - x[1]*x[1] - x[3]*x[3] - x[11]*x[11] + 2*(x[11]*x[13]) - x[13]*x[13] <= 0)
    m.Equation(x[20] + 2*(x[1]*x[4]) - x[1]*x[1] - x[4]*x[4] - x[11]*x[11] + 2*(x[11]*x[14]) - x[14]*x[14] <= 0)
    m.Equation(x[20] + 2*(x[1]*x[5]) - x[1]*x[1] - x[5]*x[5] - x[11]*x[11] + 2*(x[11]*x[15]) - x[15]*x[15] <= 0)
    m.Equation(x[20] + 2*(x[1]*x[6]) - x[1]*x[1] - x[6]*x[6] - x[11]*x[11] + 2*(x[11]*x[16]) - x[16]*x[16] <= 0)
    m.Equation(x[20] + 2*(x[1]*x[7]) - x[1]*x[1] - x[7]*x[7] - x[11]*x[11] + 2*(x[11]*x[17]) - x[17]*x[17] <= 0)
    m.Equation(x[20] + 2*(x[1]*x[8]) - x[1]*x[1] - x[8]*x[8] - x[11]*x[11] + 2*(x[11]*x[18]) - x[18]*x[18] <= 0)
    m.Equation(x[20] + 2*(x[1]*x[9]) - x[1]*x[1] - x[9]*x[9] - x[11]*x[11] + 2*(x[11]*x[19]) - x[19]*x[19] <= 0)
    m.Equation(x[20] + 2*(x[2]*x[3]) - x[2]*x[2] - x[3]*x[3] - x[12]*x[12] + 2*(x[12]*x[13]) - x[13]*x[13] <= 0)
    m.Equation(x[20] + 2*(x[2]*x[4]) - x[2]*x[2] - x[4]*x[4] - x[12]*x[12] + 2*(x[12]*x[14]) - x[14]*x[14] <= 0)
    m.Equation(x[20] + 2*(x[2]*x[5]) - x[2]*x[2] - x[5]*x[5] - x[12]*x[12] + 2*(x[12]*x[15]) - x[15]*x[15] <= 0)
    m.Equation(x[20] + 2*(x[2]*x[6]) - x[2]*x[2] - x[6]*x[6] - x[12]*x[12] + 2*(x[12]*x[16]) - x[16]*x[16] <= 0)
    m.Equation(x[20] + 2*(x[2]*x[7]) - x[2]*x[2] - x[7]*x[7] - x[12]*x[12] + 2*(x[12]*x[17]) - x[17]*x[17] <= 0)
    m.Equation(x[20] + 2*(x[2]*x[8]) - x[2]*x[2] - x[8]*x[8] - x[12]*x[12] + 2*(x[12]*x[18]) - x[18]*x[18] <= 0)
    m.Equation(x[20] + 2*(x[2]*x[9]) - x[2]*x[2] - x[9]*x[9] - x[12]*x[12] + 2*(x[12]*x[19]) - x[19]*x[19] <= 0)
    m.Equation(x[20] + 2*(x[3]*x[4]) - x[3]*x[3] - x[4]*x[4] - x[13]*x[13] + 2*(x[13]*x[14]) - x[14]*x[14] <= 0)
    m.Equation(x[20] + 2*(x[3]*x[5]) - x[3]*x[3] - x[5]*x[5] - x[13]*x[13] + 2*(x[13]*x[15]) - x[15]*x[15] <= 0)
    m.Equation(x[20] + 2*(x[3]*x[6]) - x[3]*x[3] - x[6]*x[6] - x[13]*x[13] + 2*(x[13]*x[16]) - x[16]*x[16] <= 0)
    m.Equation(x[20] + 2*(x[3]*x[7]) - x[3]*x[3] - x[7]*x[7] - x[13]*x[13] + 2*(x[13]*x[17]) - x[17]*x[17] <= 0)
    m.Equation(x[20] + 2*(x[3]*x[8]) - x[3]*x[3] - x[8]*x[8] - x[13]*x[13] + 2*(x[13]*x[18]) - x[18]*x[18] <= 0)
    m.Equation(x[20] + 2*(x[3]*x[9]) - x[3]*x[3] - x[9]*x[9] - x[13]*x[13] + 2*(x[13]*x[19]) - x[19]*x[19] <= 0)
    m.Equation(x[20] + 2*(x[4]*x[5]) - x[4]*x[4] - x[5]*x[5] - x[14]*x[14] + 2*(x[14]*x[15]) - x[15]*x[15] <= 0)
    m.Equation(x[20] + 2*(x[4]*x[6]) - x[4]*x[4] - x[6]*x[6] - x[14]*x[14] + 2*(x[14]*x[16]) - x[16]*x[16] <= 0)
    m.Equation(x[20] + 2*(x[4]*x[7]) - x[4]*x[4] - x[7]*x[7] - x[14]*x[14] + 2*(x[14]*x[17]) - x[17]*x[17] <= 0)
    m.Equation(x[20] + 2*(x[4]*x[8]) - x[4]*x[4] - x[8]*x[8] - x[14]*x[14] + 2*(x[14]*x[18]) - x[18]*x[18] <= 0)
    m.Equation(x[20] + 2*(x[4]*x[9]) - x[4]*x[4] - x[9]*x[9] - x[14]*x[14] + 2*(x[14]*x[19]) - x[19]*x[19] <= 0)
    m.Equation(x[20] + 2*(x[5]*x[6]) - x[5]*x[5] - x[6]*x[6] - x[15]*x[15] + 2*(x[15]*x[16]) - x[16]*x[16] <= 0)
    m.Equation(x[20] + 2*(x[5]*x[7]) - x[5]*x[5] - x[7]*x[7] - x[15]*x[15] + 2*(x[15]*x[17]) - x[17]*x[17] <= 0)
    m.Equation(x[20] + 2*(x[5]*x[8]) - x[5]*x[5] - x[8]*x[8] - x[15]*x[15] + 2*(x[15]*x[18]) - x[18]*x[18] <= 0)
    m.Equation(x[20] + 2*(x[5]*x[9]) - x[5]*x[5] - x[9]*x[9] - x[15]*x[15] + 2*(x[15]*x[19]) - x[19]*x[19] <= 0)
    m.Equation(x[20] + 2*(x[6]*x[7]) - x[6]*x[6] - x[7]*x[7] - x[16]*x[16] + 2*(x[16]*x[17]) - x[17]*x[17] <= 0)
    m.Equation(x[20] + 2*(x[6]*x[8]) - x[6]*x[6] - x[8]*x[8] - x[16]*x[16] + 2*(x[16]*x[18]) - x[18]*x[18] <= 0)
    m.Equation(x[20] + 2*(x[6]*x[9]) - x[6]*x[6] - x[9]*x[9] - x[16]*x[16] + 2*(x[16]*x[19]) - x[19]*x[19] <= 0)
    m.Equation(x[20] + 2*(x[7]*x[8]) - x[7]*x[7] - x[8]*x[8] - x[17]*x[17] + 2*(x[17]*x[18]) - x[18]*x[18] <= 0)
    m.Equation(x[20] + 2*(x[7]*x[9]) - x[7]*x[7] - x[9]*x[9] - x[17]*x[17] + 2*(x[17]*x[19]) - x[19]*x[19] <= 0)
    m.Equation(x[20] + 2*(x[8]*x[9]) - x[8]*x[8] - x[9]*x[9] - x[18]*x[18] + 2*(x[18]*x[19]) - x[19]*x[19] <= 0)
    m.Equation(x[11] - x[10] <= 0)
    m.Equation(x[1] - x[0] <= 0)
    m.Equation(x[2] - x[1] <= 0)
    m.Equation(x[3] - x[2] <= 0)
    m.Equation(x[4] - x[3] <= 0)
    m.Equation(x[5] - x[4] <= 0)
    m.Equation(x[6] - x[5] <= 0)
    m.Equation(x[7] - x[6] <= 0)
    m.Equation(x[8] - x[7] <= 0)
    m.Equation(x[9] - x[8] <= 0)
    m.Maximize(x[20])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
