"""tln6

Set:          X2, MINLPLib
Application:  Trim loss minimization problem
Type:         MINLP, minimize
Solver size:  84 variables (48 integer), 36 equations, 36 slacks
Model:        48 variables, 36 constraints (0 equalities), 144 linear or quadratic nonzeros
Features:     nonconvex; pure binary and integer; inequality constraints only; quadratic constraints
Reference:    15.3, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       tln6.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=0, ub=16, integer=integer) for _ in range(6)]
    x += [m.Var(1, lb=0, ub=5, integer=integer) for _ in range(36)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    m.Equation(-(x[0]*x[6]) - x[1]*x[7] - x[2]*x[8] - x[3]*x[9] - x[4]*x[10] - x[5]*x[11] <= -8)
    m.Equation(-(x[0]*x[12]) - x[1]*x[13] - x[2]*x[14] - x[3]*x[15] - x[4]*x[16] - x[5]*x[17] <= -16)
    m.Equation(-(x[0]*x[18]) - x[1]*x[19] - x[2]*x[20] - x[3]*x[21] - x[4]*x[22] - x[5]*x[23] <= -12)
    m.Equation(-(x[0]*x[24]) - x[1]*x[25] - x[2]*x[26] - x[3]*x[27] - x[4]*x[28] - x[5]*x[29] <= -7)
    m.Equation(-(x[0]*x[30]) - x[1]*x[31] - x[2]*x[32] - x[3]*x[33] - x[4]*x[34] - x[5]*x[35] <= -14)
    m.Equation(-(x[0]*x[36]) - x[1]*x[37] - x[2]*x[38] - x[3]*x[39] - x[4]*x[40] - x[5]*x[41] <= -16)
    m.Equation(330*x[6] + 360*x[12] + 380*x[18] + 430*x[24] + 490*x[30] + 530*x[36] <= 2200)
    m.Equation(330*x[7] + 360*x[13] + 380*x[19] + 430*x[25] + 490*x[31] + 530*x[37] <= 2200)
    m.Equation(330*x[8] + 360*x[14] + 380*x[20] + 430*x[26] + 490*x[32] + 530*x[38] <= 2200)
    m.Equation(330*x[9] + 360*x[15] + 380*x[21] + 430*x[27] + 490*x[33] + 530*x[39] <= 2200)
    m.Equation(330*x[10] + 360*x[16] + 380*x[22] + 430*x[28] + 490*x[34] + 530*x[40] <= 2200)
    m.Equation(330*x[11] + 360*x[17] + 380*x[23] + 430*x[29] + 490*x[35] + 530*x[41] <= 2200)
    m.Equation(-(330*x[6]) - 360*x[12] - 380*x[18] - 430*x[24] - 490*x[30] - 530*x[36] <= -2100)
    m.Equation(-(330*x[7]) - 360*x[13] - 380*x[19] - 430*x[25] - 490*x[31] - 530*x[37] <= -2100)
    m.Equation(-(330*x[8]) - 360*x[14] - 380*x[20] - 430*x[26] - 490*x[32] - 530*x[38] <= -2100)
    m.Equation(-(330*x[9]) - 360*x[15] - 380*x[21] - 430*x[27] - 490*x[33] - 530*x[39] <= -2100)
    m.Equation(-(330*x[10]) - 360*x[16] - 380*x[22] - 430*x[28] - 490*x[34] - 530*x[40] <= -2100)
    m.Equation(-(330*x[11]) - 360*x[17] - 380*x[23] - 430*x[29] - 490*x[35] - 530*x[41] <= -2100)
    m.Equation(x[6] + x[12] + x[18] + x[24] + x[30] + x[36] <= 5)
    m.Equation(x[7] + x[13] + x[19] + x[25] + x[31] + x[37] <= 5)
    m.Equation(x[8] + x[14] + x[20] + x[26] + x[32] + x[38] <= 5)
    m.Equation(x[9] + x[15] + x[21] + x[27] + x[33] + x[39] <= 5)
    m.Equation(x[10] + x[16] + x[22] + x[28] + x[34] + x[40] <= 5)
    m.Equation(x[11] + x[17] + x[23] + x[29] + x[35] + x[41] <= 5)
    m.Equation(x[42] - x[0] <= 0)
    m.Equation(x[43] - x[1] <= 0)
    m.Equation(x[44] - x[2] <= 0)
    m.Equation(x[45] - x[3] <= 0)
    m.Equation(x[46] - x[4] <= 0)
    m.Equation(x[47] - x[5] <= 0)
    m.Equation(x[0] - 16*x[42] <= 0)
    m.Equation(x[1] - 16*x[43] <= 0)
    m.Equation(x[2] - 16*x[44] <= 0)
    m.Equation(x[3] - 16*x[45] <= 0)
    m.Equation(x[4] - 16*x[46] <= 0)
    m.Equation(x[5] - 16*x[47] <= 0)
    m.Minimize(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + 0.1*x[42] + 0.2*x[43] + 0.3*x[44] + 0.4*x[45] + 0.5*x[46]
        + 0.6*x[47])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
