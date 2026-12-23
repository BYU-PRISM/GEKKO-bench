"""QPLIB_3562

Set:          Q2, QPLIB
Application:  quadratic program submitted to QPLIB; application not documented by the source
Type:         MINLP, minimize
Solver size:  105 variables (63 integer), 42 equations, 42 slacks
Model:        63 variables, 42 constraints (0 equalities), 287 linear or quadratic nonzeros
Features:     nonconvex; pure binary and integer; inequality constraints only; quadratic constraints
Reference:    15.0, best known (QPLIB qplib.solu)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       QPLIB_3562.qplib
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x += [m.Var(0, lb=0, ub=15, integer=integer) for _ in range(7)]
    x += [m.Var(0, lb=0, ub=6, integer=integer) for _ in range(49)]
    m.Equation(550*x[14] + 630*x[15] + 685*x[16] + 720*x[17] + 760*x[18] + 810*x[19] + 850*x[20] <= 3400)
    m.Equation(550*x[21] + 630*x[22] + 685*x[23] + 720*x[24] + 760*x[25] + 810*x[26] + 850*x[27] <= 3400)
    m.Equation(550*x[28] + 630*x[29] + 685*x[30] + 720*x[31] + 760*x[32] + 810*x[33] + 850*x[34] <= 3400)
    m.Equation(550*x[35] + 630*x[36] + 685*x[37] + 720*x[38] + 760*x[39] + 810*x[40] + 850*x[41] <= 3400)
    m.Equation(550*x[42] + 630*x[43] + 685*x[44] + 720*x[45] + 760*x[46] + 810*x[47] + 850*x[48] <= 3400)
    m.Equation(550*x[49] + 630*x[50] + 685*x[51] + 720*x[52] + 760*x[53] + 810*x[54] + 850*x[55] <= 3400)
    m.Equation(550*x[56] + 630*x[57] + 685*x[58] + 720*x[59] + 760*x[60] + 810*x[61] + 850*x[62] <= 3400)
    m.Equation(-(550*x[14]) - 630*x[15] - 685*x[16] - 720*x[17] - 760*x[18] - 810*x[19] - 850*x[20] <= -3200)
    m.Equation(-(550*x[21]) - 630*x[22] - 685*x[23] - 720*x[24] - 760*x[25] - 810*x[26] - 850*x[27] <= -3200)
    m.Equation(-(550*x[28]) - 630*x[29] - 685*x[30] - 720*x[31] - 760*x[32] - 810*x[33] - 850*x[34] <= -3200)
    m.Equation(-(550*x[35]) - 630*x[36] - 685*x[37] - 720*x[38] - 760*x[39] - 810*x[40] - 850*x[41] <= -3200)
    m.Equation(-(550*x[42]) - 630*x[43] - 685*x[44] - 720*x[45] - 760*x[46] - 810*x[47] - 850*x[48] <= -3200)
    m.Equation(-(550*x[49]) - 630*x[50] - 685*x[51] - 720*x[52] - 760*x[53] - 810*x[54] - 850*x[55] <= -3200)
    m.Equation(-(550*x[56]) - 630*x[57] - 685*x[58] - 720*x[59] - 760*x[60] - 810*x[61] - 850*x[62] <= -3200)
    m.Equation(x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[20] <= 6)
    m.Equation(x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] <= 6)
    m.Equation(x[28] + x[29] + x[30] + x[31] + x[32] + x[33] + x[34] <= 6)
    m.Equation(x[35] + x[36] + x[37] + x[38] + x[39] + x[40] + x[41] <= 6)
    m.Equation(x[42] + x[43] + x[44] + x[45] + x[46] + x[47] + x[48] <= 6)
    m.Equation(x[49] + x[50] + x[51] + x[52] + x[53] + x[54] + x[55] <= 6)
    m.Equation(x[56] + x[57] + x[58] + x[59] + x[60] + x[61] + x[62] <= 6)
    m.Equation(x[0] - x[7] <= 0)
    m.Equation(x[1] - x[8] <= 0)
    m.Equation(x[2] - x[9] <= 0)
    m.Equation(x[3] - x[10] <= 0)
    m.Equation(x[4] - x[11] <= 0)
    m.Equation(x[5] - x[12] <= 0)
    m.Equation(x[6] - x[13] <= 0)
    m.Equation(x[7] - 15*x[0] <= 0)
    m.Equation(x[8] - 15*x[1] <= 0)
    m.Equation(x[9] - 15*x[2] <= 0)
    m.Equation(x[10] - 15*x[3] <= 0)
    m.Equation(x[11] - 15*x[4] <= 0)
    m.Equation(x[12] - 15*x[5] <= 0)
    m.Equation(x[13] - 15*x[6] <= 0)
    m.Equation(-(x[7]*x[14]) - x[8]*x[21] - x[9]*x[28] - x[10]*x[35] - x[11]*x[42] - x[12]*x[49] - x[13]*x[56] <= -8)
    m.Equation(-(x[7]*x[15]) - x[8]*x[22] - x[9]*x[29] - x[10]*x[36] - x[11]*x[43] - x[12]*x[50] - x[13]*x[57] <= -11)
    m.Equation(-(x[7]*x[16]) - x[8]*x[23] - x[9]*x[30] - x[10]*x[37] - x[11]*x[44] - x[12]*x[51] - x[13]*x[58] <= -15)
    m.Equation(-(x[7]*x[17]) - x[8]*x[24] - x[9]*x[31] - x[10]*x[38] - x[11]*x[45] - x[12]*x[52] - x[13]*x[59] <= -5)
    m.Equation(-(x[7]*x[18]) - x[8]*x[25] - x[9]*x[32] - x[10]*x[39] - x[11]*x[46] - x[12]*x[53] - x[13]*x[60] <= -8)
    m.Equation(-(x[7]*x[19]) - x[8]*x[26] - x[9]*x[33] - x[10]*x[40] - x[11]*x[47] - x[12]*x[54] - x[13]*x[61] <= -12)
    m.Equation(-(x[7]*x[20]) - x[8]*x[27] - x[9]*x[34] - x[10]*x[41] - x[11]*x[48] - x[12]*x[55] - x[13]*x[62] <= -6)
    m.Minimize(0.1*x[0] + 0.2*x[1] + 0.3*x[2] + 0.4*x[3] + 0.5*x[4] + 0.6*x[5] + 0.7*x[6] + x[7] + x[8] + x[9] + x[10]
        + x[11] + x[12] + x[13])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
