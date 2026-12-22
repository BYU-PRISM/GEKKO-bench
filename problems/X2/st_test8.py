"""st_test8

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MIQP, minimize
Solver size:  44 variables (24 integer), 20 equations, 20 slacks
Model:        24 variables, 20 constraints (0 equalities), 96 linear or quadratic nonzeros
Features:     convex; pure integer; inequality constraints only
Reference:    -29605.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       st_test8.nl
Also in:      X1/st_test8, X3/st_test8
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=100, integer=integer) for _ in range(24)]
    m.Equation(-x[0] - x[4] - x[8] - x[12] - x[16] - x[20] <= -29)
    m.Equation(-x[1] - x[5] - x[9] - x[13] - x[17] - x[21] <= -41)
    m.Equation(-x[2] - x[6] - x[10] - x[14] - x[18] - x[22] <= -13)
    m.Equation(-x[3] - x[7] - x[11] - x[15] - x[19] - x[23] <= -21)
    m.Equation(-x[0] - x[1] - x[2] - x[3] <= -8)
    m.Equation(-x[4] - x[5] - x[6] - x[7] <= -24)
    m.Equation(-x[8] - x[9] - x[10] - x[11] <= -20)
    m.Equation(-x[12] - x[13] - x[14] - x[15] <= -24)
    m.Equation(-x[16] - x[17] - x[18] - x[19] <= -16)
    m.Equation(-x[20] - x[21] - x[22] - x[23] <= -12)
    m.Equation(x[0] + x[4] + x[8] + x[12] + x[16] + x[20] <= 29)
    m.Equation(x[1] + x[5] + x[9] + x[13] + x[17] + x[21] <= 41)
    m.Equation(x[2] + x[6] + x[10] + x[14] + x[18] + x[22] <= 13)
    m.Equation(x[3] + x[7] + x[11] + x[15] + x[19] + x[23] <= 21)
    m.Equation(x[0] + x[1] + x[2] + x[3] <= 8)
    m.Equation(x[4] + x[5] + x[6] + x[7] <= 24)
    m.Equation(x[8] + x[9] + x[10] + x[11] <= 20)
    m.Equation(x[12] + x[13] + x[14] + x[15] <= 24)
    m.Equation(x[16] + x[17] + x[18] + x[19] <= 16)
    m.Equation(x[20] + x[21] + x[22] + x[23] <= 12)
    m.Minimize(7*(x[0]*x[0]) + 300*x[0] + 4*(x[1]*x[1]) + 270*x[1] + 6*(x[2]*x[2]) - 460*x[2] + 8*(x[3]*x[3])
        + 800*x[3] + 12*(x[4]*x[4]) + 740*x[4] + 9*(x[5]*x[5]) - 600*x[5] + 14*(x[6]*x[6]) + 540*x[6]
        + 7*(x[7]*x[7]) + 380*x[7] + 13*(x[8]*x[8]) + 300*x[8] + 12*(x[9]*x[9]) - 490*x[9]
        + 8*(x[10]*x[10]) + 380*x[10] + 4*(x[11]*x[11]) + 760*x[11] + 7*(x[12]*x[12]) - 430*x[12]
        + 9*(x[13]*x[13]) + 250*x[13] + 16*(x[14]*x[14]) + 390*x[14] + 8*(x[15]*x[15]) + 600*x[15]
        + 4*(x[16]*x[16]) - 210*x[16] + 10*(x[17]*x[17]) + 830*x[17] + 21*(x[18]*x[18]) + 470*x[18]
        + 13*(x[19]*x[19]) - 680*x[19] + 17*(x[20]*x[20]) + 360*x[20] + 9*(x[21]*x[21]) + 290*x[21]
        + 8*(x[22]*x[22]) - 400*x[22] + 4*(x[23]*x[23]) + 310*x[23])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
