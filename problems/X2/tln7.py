"""tln7

Set:          X2, MINLPLib
Application:  Trim loss minimization problem
Type:         MINLP, minimize
Solver size:  105 variables (63 integer), 42 equations, 42 slacks
Model:        63 variables, 42 constraints (0 equalities), 189 linear or quadratic nonzeros
Features:     nonconvex; pure binary and integer; inequality constraints only; quadratic constraints
Reference:    15.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       tln7.nl
Also in:      X5/trimlon7
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=0, ub=15, integer=integer) for _ in range(7)]
    x += [m.Var(1, lb=0, ub=6, integer=integer) for _ in range(49)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    m.Equation(-(x[0]*x[7]) - x[1]*x[8] - x[2]*x[9] - x[3]*x[10] - x[4]*x[11] - x[5]*x[12] - x[6]*x[13] <= -8)
    m.Equation(-(x[0]*x[14]) - x[1]*x[15] - x[2]*x[16] - x[3]*x[17] - x[4]*x[18] - x[5]*x[19] - x[6]*x[20] <= -11)
    m.Equation(-(x[0]*x[21]) - x[1]*x[22] - x[2]*x[23] - x[3]*x[24] - x[4]*x[25] - x[5]*x[26] - x[6]*x[27] <= -15)
    m.Equation(-(x[0]*x[28]) - x[1]*x[29] - x[2]*x[30] - x[3]*x[31] - x[4]*x[32] - x[5]*x[33] - x[6]*x[34] <= -5)
    m.Equation(-(x[0]*x[35]) - x[1]*x[36] - x[2]*x[37] - x[3]*x[38] - x[4]*x[39] - x[5]*x[40] - x[6]*x[41] <= -8)
    m.Equation(-(x[0]*x[42]) - x[1]*x[43] - x[2]*x[44] - x[3]*x[45] - x[4]*x[46] - x[5]*x[47] - x[6]*x[48] <= -12)
    m.Equation(-(x[0]*x[49]) - x[1]*x[50] - x[2]*x[51] - x[3]*x[52] - x[4]*x[53] - x[5]*x[54] - x[6]*x[55] <= -6)
    m.Equation(550*x[7] + 630*x[14] + 685*x[21] + 720*x[28] + 760*x[35] + 810*x[42] + 850*x[49] <= 3400)
    m.Equation(550*x[8] + 630*x[15] + 685*x[22] + 720*x[29] + 760*x[36] + 810*x[43] + 850*x[50] <= 3400)
    m.Equation(550*x[9] + 630*x[16] + 685*x[23] + 720*x[30] + 760*x[37] + 810*x[44] + 850*x[51] <= 3400)
    m.Equation(550*x[10] + 630*x[17] + 685*x[24] + 720*x[31] + 760*x[38] + 810*x[45] + 850*x[52] <= 3400)
    m.Equation(550*x[11] + 630*x[18] + 685*x[25] + 720*x[32] + 760*x[39] + 810*x[46] + 850*x[53] <= 3400)
    m.Equation(550*x[12] + 630*x[19] + 685*x[26] + 720*x[33] + 760*x[40] + 810*x[47] + 850*x[54] <= 3400)
    m.Equation(550*x[13] + 630*x[20] + 685*x[27] + 720*x[34] + 760*x[41] + 810*x[48] + 850*x[55] <= 3400)
    m.Equation(-(550*x[7]) - 630*x[14] - 685*x[21] - 720*x[28] - 760*x[35] - 810*x[42] - 850*x[49] <= -3200)
    m.Equation(-(550*x[8]) - 630*x[15] - 685*x[22] - 720*x[29] - 760*x[36] - 810*x[43] - 850*x[50] <= -3200)
    m.Equation(-(550*x[9]) - 630*x[16] - 685*x[23] - 720*x[30] - 760*x[37] - 810*x[44] - 850*x[51] <= -3200)
    m.Equation(-(550*x[10]) - 630*x[17] - 685*x[24] - 720*x[31] - 760*x[38] - 810*x[45] - 850*x[52] <= -3200)
    m.Equation(-(550*x[11]) - 630*x[18] - 685*x[25] - 720*x[32] - 760*x[39] - 810*x[46] - 850*x[53] <= -3200)
    m.Equation(-(550*x[12]) - 630*x[19] - 685*x[26] - 720*x[33] - 760*x[40] - 810*x[47] - 850*x[54] <= -3200)
    m.Equation(-(550*x[13]) - 630*x[20] - 685*x[27] - 720*x[34] - 760*x[41] - 810*x[48] - 850*x[55] <= -3200)
    m.Equation(x[7] + x[14] + x[21] + x[28] + x[35] + x[42] + x[49] <= 6)
    m.Equation(x[8] + x[15] + x[22] + x[29] + x[36] + x[43] + x[50] <= 6)
    m.Equation(x[9] + x[16] + x[23] + x[30] + x[37] + x[44] + x[51] <= 6)
    m.Equation(x[10] + x[17] + x[24] + x[31] + x[38] + x[45] + x[52] <= 6)
    m.Equation(x[11] + x[18] + x[25] + x[32] + x[39] + x[46] + x[53] <= 6)
    m.Equation(x[12] + x[19] + x[26] + x[33] + x[40] + x[47] + x[54] <= 6)
    m.Equation(x[13] + x[20] + x[27] + x[34] + x[41] + x[48] + x[55] <= 6)
    m.Equation(x[56] - x[0] <= 0)
    m.Equation(x[57] - x[1] <= 0)
    m.Equation(x[58] - x[2] <= 0)
    m.Equation(x[59] - x[3] <= 0)
    m.Equation(x[60] - x[4] <= 0)
    m.Equation(x[61] - x[5] <= 0)
    m.Equation(x[62] - x[6] <= 0)
    m.Equation(x[0] - 15*x[56] <= 0)
    m.Equation(x[1] - 15*x[57] <= 0)
    m.Equation(x[2] - 15*x[58] <= 0)
    m.Equation(x[3] - 15*x[59] <= 0)
    m.Equation(x[4] - 15*x[60] <= 0)
    m.Equation(x[5] - 15*x[61] <= 0)
    m.Equation(x[6] - 15*x[62] <= 0)
    m.Minimize(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + 0.1*x[56] + 0.2*x[57] + 0.3*x[58] + 0.4*x[59]
        + 0.5*x[60] + 0.6*x[61] + 0.7*x[62])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
