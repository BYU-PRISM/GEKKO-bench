"""waternd1

Set:          X2, MINLPLib
Application:  Water Network Design
Type:         MINLP, minimize
Solver size:  109 variables (20 integer), 83 equations, 41 slacks
Model:        68 variables, 83 constraints (42 equalities), 187 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; functions: powers; fixed variables
Reference:    606763.1675, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       waternd1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=40) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=50) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=40))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=40))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=40))
    x.append(m.Var(0, lb=0, ub=50))
    x += [m.Var(0, lb=0, ub=90) for _ in range(4)]
    x.append(m.Param(40))
    x.append(m.Param(50))
    x += [m.Var(0, lb=0, ub=90) for _ in range(2)]
    x.append(m.Var(40, lb=40, ub=90))
    x.append(m.Param(25))
    x.append(m.Param(37.5))
    x += [m.Var(20, lb=20, ub=70) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=70) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=3.5))
    x += [m.Var(0, lb=0, ub=70) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=3.5))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=37.5))
    x += [m.Var(0, lb=0, ub=70) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=3.5))
    x += [m.Var(0, lb=0, ub=70) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=3.5))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=40))
    x.append(m.Var(0, lb=0, ub=50))
    x += [m.Var(0, lb=0, ub=90) for _ in range(4)]
    x.append(m.Var(40, lb=40, ub=90))
    x += [m.Param(0) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=50) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(20)]
    m.Equation(40*x[50] - x[1]*x[23] - x[8]*x[29] - x[10]*x[31] == 0)
    m.Equation(40*x[51] - x[1]*x[24] - x[8]*x[30] - x[10]*x[32] == 0)
    m.Equation(50*x[52] - x[0]*x[21] - x[9]*x[29] - x[11]*x[31] == 0)
    m.Equation(50*x[53] - x[0]*x[22] - x[9]*x[30] - x[11]*x[32] == 0)
    m.Equation(40*x[50] - x[16]*x[21] == -1000)
    m.Equation(40*x[51] - x[16]*x[22] == -1500)
    m.Equation(50*x[52] - x[17]*x[23] == -1000)
    m.Equation(50*x[53] - x[17]*x[24] == -1000)
    m.Equation(x[18]*x[25] - x[13]*x[39] - x[2]*x[33] - x[4]*x[35] == 0)
    m.Equation(x[18]*x[26] - x[13]*x[40] - x[2]*x[34] - x[4]*x[36] == 0)
    m.Equation(x[19]*x[27] - x[12]*x[37] - x[3]*x[33] - x[5]*x[35] == 0)
    m.Equation(x[19]*x[28] - x[12]*x[38] - x[3]*x[34] - x[5]*x[36] == 0)
    m.Equation(x[20]*x[41] - x[6]*x[33] - x[7]*x[35] - x[14]*x[37] - x[15]*x[39] == 0)
    m.Equation(x[20]*x[42] - x[6]*x[34] - x[7]*x[36] - x[14]*x[38] - x[15]*x[40] == 0)
    m.Equation(-(0.95*(x[18]*x[25])) - x[20]*x[41] == -2000)
    m.Equation(-(0.95*(x[19]*x[28])) - x[20]*x[42] == -2500)
    m.Equation(x[49] - x[43] - x[44] - x[45] - x[46] == 0)
    m.Equation(-x[1] - x[8] - x[10] - x[43] == -40)
    m.Equation(-x[0] - x[9] - x[11] - x[44] == -50)
    m.Equation(-x[16] == -40)
    m.Equation(-x[17] == -50)
    m.Equation(x[16] - x[0] - x[2] - x[3] - x[6] == 0)
    m.Equation(x[17] - x[1] - x[4] - x[5] - x[7] == 0)
    m.Equation(x[33] - x[21] == 0)
    m.Equation(x[34] - x[22] == 0)
    m.Equation(x[35] - x[23] == 0)
    m.Equation(x[36] - x[24] == 0)
    m.Equation(x[18] - x[2] - x[4] - x[13] - x[45] == 0)
    m.Equation(x[19] - x[3] - x[5] - x[12] - x[46] == 0)
    m.Equation(x[18] - x[47] == 0)
    m.Equation(x[19] - x[48] == 0)
    m.Equation(x[29] - 0.0499999999999999*x[25] == 0)
    m.Equation(x[30] - x[26] == 0)
    m.Equation(x[31] - x[27] == 0)
    m.Equation(x[32] - 0.0499999999999999*x[28] == 0)
    m.Equation(x[47] - x[8] - x[9] - x[12] - x[14] == 0)
    m.Equation(x[48] - x[10] - x[11] - x[13] - x[15] == 0)
    m.Equation(x[37] - x[29] == 0)
    m.Equation(x[38] - x[30] == 0)
    m.Equation(x[39] - x[31] == 0)
    m.Equation(x[40] - x[32] == 0)
    m.Equation(x[20] - x[6] - x[7] - x[14] - x[15] == 0)
    m.Equation(x[8] - 40*x[70] <= 0)
    m.Equation(x[9] - 50*x[71] <= 0)
    m.Equation(x[10] - 40*x[72] <= 0)
    m.Equation(x[11] - 50*x[73] <= 0)
    m.Equation(-x[8] <= 0)
    m.Equation(-x[9] <= 0)
    m.Equation(-x[10] <= 0)
    m.Equation(-x[11] <= 0)
    m.Equation(x[0] - 40*x[58] <= 0)
    m.Equation(x[1] - 40*x[59] <= 0)
    m.Equation(-x[0] <= 0)
    m.Equation(-x[1] <= 0)
    m.Equation(x[2] - 40*x[60] <= 0)
    m.Equation(x[3] - 40*x[61] <= 0)
    m.Equation(x[4] - 50*x[62] <= 0)
    m.Equation(x[5] - 50*x[63] <= 0)
    m.Equation(-x[2] <= 0)
    m.Equation(-x[3] <= 0)
    m.Equation(-x[4] <= 0)
    m.Equation(-x[5] <= 0)
    m.Equation(x[6] - 40*x[64] <= 0)
    m.Equation(x[7] - 50*x[65] <= 0)
    m.Equation(-x[6] <= 0)
    m.Equation(-x[7] <= 0)
    m.Equation(x[14] - 90*x[66] <= 0)
    m.Equation(x[15] - 90*x[67] <= 0)
    m.Equation(-x[14] <= 0)
    m.Equation(-x[15] <= 0)
    m.Equation(x[12] - 90*x[68] <= 0)
    m.Equation(x[13] - 90*x[69] <= 0)
    m.Equation(-x[12] <= 0)
    m.Equation(-x[13] <= 0)
    m.Equation(x[43] - 40*x[54] <= 0)
    m.Equation(x[44] - 50*x[55] <= 0)
    m.Equation(-x[43] <= 0)
    m.Equation(-x[44] <= 0)
    m.Equation(x[45] - 90*x[56] <= 0)
    m.Equation(x[46] - 90*x[57] <= 0)
    m.Equation(-x[45] <= 0)
    m.Equation(-x[46] <= 0)
    m.Equation(x[54] + x[55] + x[56] + x[57] + x[58] + x[59] + x[60] + x[61] + x[62] + x[63] + x[64] + x[65] + x[66]
        + x[67] + x[68] + x[69] + x[70] + x[71] + x[72] + x[73] <= 20)
    m.Minimize(8000*x[49] + 0.6*x[54] + 0.6*x[55] + 0.6*x[56] + 0.6*x[57] + 0.6*x[58] + 0.6*x[59] + 0.6*x[60]
        + 0.6*x[61] + 0.6*x[62] + 0.6*x[63] + 0.6*x[64] + 0.6*x[65] + 0.6*x[66] + 0.6*x[67] + 0.6*x[68]
        + 0.6*x[69] + 0.6*x[70] + 0.6*x[71] + 0.6*x[72] + 0.6*x[73]
        + 0.1*(16800*(x[47] + 0.001)**0.7 + 12600*(x[48] + 0.001)**0.7) + 8000*x[47] + 53.6*x[48]
        + 0.1*(100*(x[43] + 0.001)**0.6 + 100*(x[44] + 0.001)**0.6 + 100*(x[45] + 0.001)**0.6
        + 100*(x[46] + 0.001)**0.6 + 100*(x[0] + 0.001)**0.6 + 100*(x[1] + 0.001)**0.6
        + 100*(x[2] + 0.001)**0.6 + 100*(x[3] + 0.001)**0.6 + 100*(x[4] + 0.001)**0.6
        + 100*(x[5] + 0.001)**0.6 + 100*(x[6] + 0.001)**0.6 + 100*(x[7] + 0.001)**0.6
        + 100*(x[8] + 0.001)**0.6 + 100*(x[9] + 0.001)**0.6 + 100*(x[10] + 0.001)**0.6
        + 100*(x[11] + 0.001)**0.6 + 100*(x[14] + 0.001)**0.6 + 100*(x[15] + 0.001)**0.6
        + 100*(x[12] + 0.001)**0.6 + 100*(x[13] + 0.001)**0.6)
        + 48*x[43] + 48*x[44] + 48*x[45] + 48*x[46] + 48*x[0] + 48*x[1] + 48*x[2] + 48*x[3] + 48*x[4]
        + 48*x[5] + 48*x[6] + 48*x[7] + 48*x[8] + 48*x[9] + 48*x[10] + 48*x[11] + 48*x[12] + 48*x[13]
        + 48*x[14] + 48*x[15])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
