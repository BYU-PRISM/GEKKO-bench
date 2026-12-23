"""ex2_1_8

Set:          X2, MINLPLib
Application:  concave or indefinite QP (Floudas and Pardalos test set)
Type:         QP, minimize
Solver size:  24 variables (0 integer), 10 equations, 0 slacks
Model:        24 variables, 10 constraints (10 equalities), 48 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only
Reference:    15639.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex2_1_8.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(6, lb=0, ub=100))
    x.append(m.Var(2, lb=0, ub=100))
    x += [m.Var(0, lb=0, ub=100) for _ in range(3)]
    x.append(m.Var(3, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(21, lb=0, ub=100))
    x.append(m.Var(20, lb=0, ub=100))
    x += [m.Var(0, lb=0, ub=100) for _ in range(3)]
    x.append(m.Var(24, lb=0, ub=100))
    x += [m.Var(0, lb=0, ub=100) for _ in range(3)]
    x.append(m.Var(3, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(13, lb=0, ub=100))
    x += [m.Var(0, lb=0, ub=100) for _ in range(2)]
    x.append(m.Var(12, lb=0, ub=100))
    x += [m.Var(0, lb=0, ub=100) for _ in range(2)]
    m.Equation(x[0] + x[1] + x[2] + x[3] == 8)
    m.Equation(x[4] + x[5] + x[6] + x[7] == 24)
    m.Equation(x[8] + x[9] + x[10] + x[11] == 20)
    m.Equation(x[12] + x[13] + x[14] + x[15] == 24)
    m.Equation(x[16] + x[17] + x[18] + x[19] == 16)
    m.Equation(x[20] + x[21] + x[22] + x[23] == 12)
    m.Equation(x[0] + x[4] + x[8] + x[12] + x[16] + x[20] == 29)
    m.Equation(x[1] + x[5] + x[9] + x[13] + x[17] + x[21] == 41)
    m.Equation(x[2] + x[6] + x[10] + x[14] + x[18] + x[22] == 13)
    m.Equation(x[3] + x[7] + x[11] + x[15] + x[19] + x[23] == 21)
    m.Minimize(300*x[0] - 7*(x[0]*x[0]) - 4*(x[1]*x[1]) + 270*x[1] - 6*(x[2]*x[2]) + 460*x[2] - 8*(x[3]*x[3])
        + 800*x[3] - 12*(x[4]*x[4]) + 740*x[4] - 9*(x[5]*x[5]) + 600*x[5] - 14*(x[6]*x[6]) + 540*x[6]
        - 7*(x[7]*x[7]) + 380*x[7] - 13*(x[8]*x[8]) + 300*x[8] - 12*(x[9]*x[9]) + 490*x[9]
        - 8*(x[10]*x[10]) + 380*x[10] - 4*(x[11]*x[11]) + 760*x[11] - 7*(x[12]*x[12]) + 430*x[12]
        - 9*(x[13]*x[13]) + 250*x[13] - 16*(x[14]*x[14]) + 390*x[14] - 8*(x[15]*x[15]) + 600*x[15]
        - 4*(x[16]*x[16]) + 210*x[16] - 10*(x[17]*x[17]) + 830*x[17] - 21*(x[18]*x[18]) + 470*x[18]
        - 13*(x[19]*x[19]) + 680*x[19] - 17*(x[20]*x[20]) + 360*x[20] - 9*(x[21]*x[21]) + 290*x[21]
        - 8*(x[22]*x[22]) + 400*x[22] - 4*(x[23]*x[23]) + 310*x[23])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
