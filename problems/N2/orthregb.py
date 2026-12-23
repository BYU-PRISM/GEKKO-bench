"""orthregb

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  orthogonal regression problem. The problem is to fit (orthogonally) an ellipse to a set of 6
              points in the 3D space. These points are compatible with this constraint
Type:         NLP, minimize
Solver size:  27 variables (0 integer), 6 equations, 0 slacks
Model:        27 variables, 6 constraints (6 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; nonlinear constraints
Reference:    -1.09906936691e-08, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       orthregb.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(9.5) for _ in range(2)]
    x.append(m.Var(0.5))
    x.append(m.Var(6.5))
    x.append(m.Var(-5.5))
    x.append(m.Var(0.5))
    x += [m.Var(-8.5) for _ in range(2)]
    x.append(m.Var(0.5))
    x.append(m.Var(-5.5))
    x.append(m.Var(6.5))
    x += [m.Var(0.5) for _ in range(3)]
    x.append(m.Var(7.5))
    x += [m.Var(0.5) for _ in range(2)]
    x.append(m.Var(-6.5))
    x.append(m.Var(1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(1))
    x.append(m.Var(0))
    x.append(m.Var(1))
    x += [m.Var(0) for _ in range(3)]
    m.Equation(x[18]*x[0]*x[0] + 2*(x[19]*x[0]*x[1]) + x[21]*x[1]*x[1] - 2*(x[24]*x[0]) - 2*(x[25]*x[1])
        + 2*(x[20]*x[0]*x[2]) + 2*(x[22]*x[1]*x[2]) + x[23]*x[2]*x[2] - 2*(x[26]*x[2]) == 1)
    m.Equation(x[18]*x[3]*x[3] + 2*(x[19]*x[3]*x[4]) + x[21]*x[4]*x[4] - 2*(x[24]*x[3]) - 2*(x[25]*x[4])
        + 2*(x[20]*x[3]*x[5]) + 2*(x[22]*x[4]*x[5]) + x[23]*x[5]*x[5] - 2*(x[26]*x[5]) == 1)
    m.Equation(x[18]*x[6]*x[6] + 2*(x[19]*x[6]*x[7]) + x[21]*x[7]*x[7] - 2*(x[24]*x[6]) - 2*(x[25]*x[7])
        + 2*(x[20]*x[6]*x[8]) + 2*(x[22]*x[7]*x[8]) + x[23]*x[8]*x[8] - 2*(x[26]*x[8]) == 1)
    m.Equation(x[18]*x[9]*x[9] + 2*(x[19]*x[9]*x[10]) + x[21]*x[10]*x[10] - 2*(x[24]*x[9]) - 2*(x[25]*x[10])
        + 2*(x[20]*x[9]*x[11]) + 2*(x[22]*x[10]*x[11]) + x[23]*x[11]*x[11] - 2*(x[26]*x[11]) == 1)
    m.Equation(x[18]*x[12]*x[12] + 2*(x[19]*x[12]*x[13]) + x[21]*x[13]*x[13] - 2*(x[24]*x[12]) - 2*(x[25]*x[13])
        + 2*(x[20]*x[12]*x[14]) + 2*(x[22]*x[13]*x[14]) + x[23]*x[14]*x[14] - 2*(x[26]*x[14]) == 1)
    m.Equation(x[18]*x[15]*x[15] + 2*(x[19]*x[15]*x[16]) + x[21]*x[16]*x[16] - 2*(x[24]*x[15]) - 2*(x[25]*x[16])
        + 2*(x[20]*x[15]*x[17]) + 2*(x[22]*x[16]*x[17]) + x[23]*x[17]*x[17] - 2*(x[26]*x[17]) == 1)
    m.Minimize((x[0] - 9.5)*(x[0] - 9.5) + (x[1] - 9.5)*(x[1] - 9.5) + (x[2] - 0.5)*(x[2] - 0.5)
        + (x[3] - 6.5)*(x[3] - 6.5) + (x[4] + 5.5)*(x[4] + 5.5) + (x[5] - 0.5)*(x[5] - 0.5)
        + (x[6] + 8.5)*(x[6] + 8.5) + (x[7] + 8.5)*(x[7] + 8.5) + (x[8] - 0.5)*(x[8] - 0.5)
        + (x[9] + 5.5)*(x[9] + 5.5) + (x[10] - 6.5)*(x[10] - 6.5) + (x[11] - 0.5)*(x[11] - 0.5)
        + (x[12] - 0.5)*(x[12] - 0.5) + (x[13] - 0.5)*(x[13] - 0.5) + (x[14] - 7.5)*(x[14] - 7.5)
        + (x[15] - 0.5)*(x[15] - 0.5) + (x[16] - 0.5)*(x[16] - 0.5) + (x[17] + 6.5)*(x[17] + 6.5))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
