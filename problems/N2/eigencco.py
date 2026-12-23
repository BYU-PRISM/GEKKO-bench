"""eigencco

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Solving symmetric eigenvalue problems as systems of nonlinear equations
Type:         NLP, minimize
Solver size:  30 variables (0 integer), 15 equations, 0 slacks
Model:        30 variables, 15 constraints (15 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; quadratic constraints
Reference:    3.97761818754e-22, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       eigencco.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1))
    x += [m.Var(0) for _ in range(5)]
    x.append(m.Var(1))
    x += [m.Var(0) for _ in range(5)]
    x.append(m.Var(1))
    x += [m.Var(0) for _ in range(5)]
    x.append(m.Var(1))
    x += [m.Var(0) for _ in range(5)]
    x += [m.Var(1) for _ in range(6)]
    m.Equation(x[0]*x[1] + x[5]*x[6] + x[10]*x[11] + x[15]*x[16] + x[20]*x[21] == 0)
    m.Equation(x[0]*x[2] + x[5]*x[7] + x[10]*x[12] + x[15]*x[17] + x[20]*x[22] == 0)
    m.Equation(x[1]*x[2] + x[6]*x[7] + x[11]*x[12] + x[16]*x[17] + x[21]*x[22] == 0)
    m.Equation(x[0]*x[3] + x[5]*x[8] + x[10]*x[13] + x[15]*x[18] + x[20]*x[23] == 0)
    m.Equation(x[1]*x[3] + x[6]*x[8] + x[11]*x[13] + x[16]*x[18] + x[21]*x[23] == 0)
    m.Equation(x[2]*x[3] + x[7]*x[8] + x[12]*x[13] + x[17]*x[18] + x[22]*x[23] == 0)
    m.Equation(x[0]*x[4] + x[5]*x[9] + x[10]*x[14] + x[15]*x[19] + x[20]*x[24] == 0)
    m.Equation(x[1]*x[4] + x[6]*x[9] + x[11]*x[14] + x[16]*x[19] + x[21]*x[24] == 0)
    m.Equation(x[2]*x[4] + x[7]*x[9] + x[12]*x[14] + x[17]*x[19] + x[22]*x[24] == 0)
    m.Equation(x[3]*x[4] + x[8]*x[9] + x[13]*x[14] + x[18]*x[19] + x[23]*x[24] == 0)
    m.Equation(x[0]*x[0] + x[5]*x[5] + x[10]*x[10] + x[15]*x[15] + x[20]*x[20] == 1)
    m.Equation(x[1]*x[1] + x[6]*x[6] + x[11]*x[11] + x[16]*x[16] + x[21]*x[21] == 1)
    m.Equation(x[2]*x[2] + x[7]*x[7] + x[12]*x[12] + x[17]*x[17] + x[22]*x[22] == 1)
    m.Equation(x[3]*x[3] + x[8]*x[8] + x[13]*x[13] + x[18]*x[18] + x[23]*x[23] == 1)
    m.Equation(x[4]*x[4] + x[9]*x[9] + x[14]*x[14] + x[19]*x[19] + x[24]*x[24] == 1)
    m.Minimize((x[0]*x[0]*x[25] + x[5]*x[5]*x[26] + x[10]*x[10]*x[27] + x[15]*x[15]*x[28] + x[20]*x[20]*x[29] - 2)**2
        + (x[0]*x[1]*x[25] + x[5]*x[6]*x[26] + x[10]*x[11]*x[27] + x[15]*x[16]*x[28] + x[20]*x[21]*x[29] - 1)**2
        + (x[1]*x[1]*x[25] + x[6]*x[6]*x[26] + x[11]*x[11]*x[27] + x[16]*x[16]*x[28] + x[21]*x[21]*x[29] - 1)**2
        + (x[0]*x[2]*x[25] + x[5]*x[7]*x[26] + x[10]*x[12]*x[27] + x[15]*x[17]*x[28] + x[20]*x[22]*x[29])**2
        + (x[1]*x[2]*x[25] + x[6]*x[7]*x[26] + x[11]*x[12]*x[27] + x[16]*x[17]*x[28] + x[21]*x[22]*x[29] - 1)**2
        + (x[2]*x[2]*x[25] + x[7]*x[7]*x[26] + x[12]*x[12]*x[27] + x[17]*x[17]*x[28] + x[22]*x[22]*x[29])**2
        + (x[0]*x[3]*x[25] + x[5]*x[8]*x[26] + x[10]*x[13]*x[27] + x[15]*x[18]*x[28] + x[20]*x[23]*x[29])**2
        + (x[1]*x[3]*x[25] + x[6]*x[8]*x[26] + x[11]*x[13]*x[27] + x[16]*x[18]*x[28] + x[21]*x[23]*x[29])**2
        + (x[2]*x[3]*x[25] + x[7]*x[8]*x[26] + x[12]*x[13]*x[27] + x[17]*x[18]*x[28] + x[22]*x[23]*x[29] - 1)**2
        + (x[3]*x[3]*x[25] + x[8]*x[8]*x[26] + x[13]*x[13]*x[27] + x[18]*x[18]*x[28] + x[23]*x[23]*x[29] + 1)**2
        + (x[0]*x[4]*x[25] + x[5]*x[9]*x[26] + x[10]*x[14]*x[27] + x[15]*x[19]*x[28] + x[20]*x[24]*x[29])**2
        + (x[1]*x[4]*x[25] + x[6]*x[9]*x[26] + x[11]*x[14]*x[27] + x[16]*x[19]*x[28] + x[21]*x[24]*x[29])**2
        + (x[2]*x[4]*x[25] + x[7]*x[9]*x[26] + x[12]*x[14]*x[27] + x[17]*x[19]*x[28] + x[22]*x[24]*x[29])**2
        + (x[3]*x[4]*x[25] + x[8]*x[9]*x[26] + x[13]*x[14]*x[27] + x[18]*x[19]*x[28] + x[23]*x[24]*x[29] - 1)**2
        + (x[4]*x[4]*x[25] + x[9]*x[9]*x[26] + x[14]*x[14]*x[27] + x[19]*x[19]*x[28] + x[24]*x[24]*x[29] + 2)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
