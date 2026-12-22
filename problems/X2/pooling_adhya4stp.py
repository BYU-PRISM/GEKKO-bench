"""pooling_adhya4stp

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         NLP, minimize
Solver size:  111 variables (0 integer), 119 equations, 35 slacks
Model:        76 variables, 119 constraints (84 equalities), 400 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -877.6457399, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       pooling_adhya4stp.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=85) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=15))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=15) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(0, lb=0, ub=15))
    x += [m.Var(0, lb=0, ub=1) for _ in range(18)]
    x.append(m.Var(0, lb=0, ub=15))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=15) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=15) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=15) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=15) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=15) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=15) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=15) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(0, lb=0, ub=15))
    m.Equation(x[36] - x[18]*x[8] == 0)
    m.Equation(x[37] - x[18]*x[9] == 0)
    m.Equation(x[38] - x[18]*x[10] == 0)
    m.Equation(x[39] - x[18]*x[11] == 0)
    m.Equation(x[40] - x[18]*x[12] == 0)
    m.Equation(x[41] - x[19]*x[8] == 0)
    m.Equation(x[42] - x[19]*x[9] == 0)
    m.Equation(x[43] - x[19]*x[10] == 0)
    m.Equation(x[44] - x[19]*x[11] == 0)
    m.Equation(x[45] - x[19]*x[12] == 0)
    m.Equation(x[46] - x[20]*x[8] == 0)
    m.Equation(x[47] - x[20]*x[9] == 0)
    m.Equation(x[48] - x[20]*x[10] == 0)
    m.Equation(x[49] - x[20]*x[11] == 0)
    m.Equation(x[50] - x[20]*x[12] == 0)
    m.Equation(x[51] - x[21]*x[8] == 0)
    m.Equation(x[52] - x[21]*x[9] == 0)
    m.Equation(x[53] - x[21]*x[10] == 0)
    m.Equation(x[54] - x[21]*x[11] == 0)
    m.Equation(x[55] - x[21]*x[12] == 0)
    m.Equation(x[56] - x[22]*x[13] == 0)
    m.Equation(x[57] - x[22]*x[14] == 0)
    m.Equation(x[58] - x[22]*x[15] == 0)
    m.Equation(x[59] - x[22]*x[16] == 0)
    m.Equation(x[60] - x[22]*x[17] == 0)
    m.Equation(x[61] - x[23]*x[13] == 0)
    m.Equation(x[62] - x[23]*x[14] == 0)
    m.Equation(x[63] - x[23]*x[15] == 0)
    m.Equation(x[64] - x[23]*x[16] == 0)
    m.Equation(x[65] - x[23]*x[17] == 0)
    m.Equation(x[66] - x[24]*x[13] == 0)
    m.Equation(x[67] - x[24]*x[14] == 0)
    m.Equation(x[68] - x[24]*x[15] == 0)
    m.Equation(x[69] - x[24]*x[16] == 0)
    m.Equation(x[70] - x[24]*x[17] == 0)
    m.Equation(x[71] - x[25]*x[13] == 0)
    m.Equation(x[72] - x[25]*x[14] == 0)
    m.Equation(x[73] - x[25]*x[15] == 0)
    m.Equation(x[74] - x[25]*x[16] == 0)
    m.Equation(x[75] - x[25]*x[17] == 0)
    m.Equation(x[36] - x[26]*x[0] == 0)
    m.Equation(x[37] - x[27]*x[0] == 0)
    m.Equation(x[38] - x[28]*x[0] == 0)
    m.Equation(x[39] - x[29]*x[0] == 0)
    m.Equation(x[40] - x[30]*x[0] == 0)
    m.Equation(x[41] - x[26]*x[1] == 0)
    m.Equation(x[42] - x[27]*x[1] == 0)
    m.Equation(x[43] - x[28]*x[1] == 0)
    m.Equation(x[44] - x[29]*x[1] == 0)
    m.Equation(x[45] - x[30]*x[1] == 0)
    m.Equation(x[46] - x[26]*x[2] == 0)
    m.Equation(x[47] - x[27]*x[2] == 0)
    m.Equation(x[48] - x[28]*x[2] == 0)
    m.Equation(x[49] - x[29]*x[2] == 0)
    m.Equation(x[50] - x[30]*x[2] == 0)
    m.Equation(x[51] - x[26]*x[3] == 0)
    m.Equation(x[52] - x[27]*x[3] == 0)
    m.Equation(x[53] - x[28]*x[3] == 0)
    m.Equation(x[54] - x[29]*x[3] == 0)
    m.Equation(x[55] - x[30]*x[3] == 0)
    m.Equation(x[56] - x[31]*x[4] == 0)
    m.Equation(x[57] - x[32]*x[4] == 0)
    m.Equation(x[58] - x[33]*x[4] == 0)
    m.Equation(x[59] - x[34]*x[4] == 0)
    m.Equation(x[60] - x[35]*x[4] == 0)
    m.Equation(x[61] - x[31]*x[5] == 0)
    m.Equation(x[62] - x[32]*x[5] == 0)
    m.Equation(x[63] - x[33]*x[5] == 0)
    m.Equation(x[64] - x[34]*x[5] == 0)
    m.Equation(x[65] - x[35]*x[5] == 0)
    m.Equation(x[66] - x[31]*x[6] == 0)
    m.Equation(x[67] - x[32]*x[6] == 0)
    m.Equation(x[68] - x[33]*x[6] == 0)
    m.Equation(x[69] - x[34]*x[6] == 0)
    m.Equation(x[70] - x[35]*x[6] == 0)
    m.Equation(x[71] - x[31]*x[7] == 0)
    m.Equation(x[72] - x[32]*x[7] == 0)
    m.Equation(x[73] - x[33]*x[7] == 0)
    m.Equation(x[74] - x[34]*x[7] == 0)
    m.Equation(x[75] - x[35]*x[7] == 0)
    m.Equation(x[36] + x[37] + x[38] + x[39] + x[40] <= 85)
    m.Equation(x[41] + x[42] + x[43] + x[44] + x[45] <= 85)
    m.Equation(x[46] + x[47] + x[48] + x[49] + x[50] <= 85)
    m.Equation(x[51] + x[52] + x[53] + x[54] + x[55] <= 85)
    m.Equation(x[56] + x[57] + x[58] + x[59] + x[60] <= 85)
    m.Equation(x[61] + x[62] + x[63] + x[64] + x[65] <= 85)
    m.Equation(x[66] + x[67] + x[68] + x[69] + x[70] <= 85)
    m.Equation(x[71] + x[72] + x[73] + x[74] + x[75] <= 85)
    m.Equation(x[36] + x[37] + x[38] + x[39] + x[40] + x[41] + x[42] + x[43] + x[44] + x[45] + x[46] + x[47] + x[48]
        + x[49] + x[50] + x[51] + x[52] + x[53] + x[54] + x[55] <= 85)
    m.Equation(x[56] + x[57] + x[58] + x[59] + x[60] + x[61] + x[62] + x[63] + x[64] + x[65] + x[66] + x[67] + x[68]
        + x[69] + x[70] + x[71] + x[72] + x[73] + x[74] + x[75] <= 85)
    m.Equation(x[36] + x[41] + x[46] + x[51] + x[56] + x[61] + x[66] + x[71] <= 15)
    m.Equation(x[37] + x[42] + x[47] + x[52] + x[57] + x[62] + x[67] + x[72] <= 25)
    m.Equation(x[38] + x[43] + x[48] + x[53] + x[58] + x[63] + x[68] + x[73] <= 10)
    m.Equation(x[39] + x[44] + x[49] + x[54] + x[59] + x[64] + x[69] + x[74] <= 20)
    m.Equation(x[40] + x[45] + x[50] + x[55] + x[60] + x[65] + x[70] + x[75] <= 15)
    m.Equation(0.2*x[41] - 0.7*x[36] + 0.3*x[51] + 0.4*x[56] + 0.3*x[66] + 0.2*x[71] <= 0)
    m.Equation(0.2*x[36] + 0.1*x[41] + 0.2*x[46] - 0.5*x[51] + 0.1*x[56] - 0.6*x[61] - 0.2*x[66]
        - 0.0999999999999999*x[71] <= 0)
    m.Equation(0.3*x[41] - 0.0999999999999999*x[36] + 0.3*x[51] + 0.2*x[56] + 0.1*x[66] - 0.2*x[71] <= 0)
    m.Equation(0.3*x[56] - 0.7*x[36] - 0.0999999999999999*x[41] - 0.3*x[46] - 0.4*x[51] + 0.3*x[61] - 0.2*x[66]
        - 0.0999999999999999*x[71] <= 0)
    m.Equation(0.1*x[52] - 0.9*x[37] - 0.2*x[47] + 0.2*x[57] - 0.2*x[62] + 0.1*x[67] <= 0)
    m.Equation(0.6*x[37] + 0.5*x[42] + 0.6*x[47] - 0.1*x[52] + 0.5*x[57] - 0.2*x[62] + 0.2*x[67] + 0.3*x[72] <= 0)
    m.Equation(-(0.5*x[37]) - 0.1*x[42] - 0.4*x[47] - 0.1*x[52] - 0.2*x[57] - 0.4*x[62] - 0.3*x[67] - 0.6*x[72] <= 0)
    m.Equation(0.2*x[42] - 0.4*x[37] - 0.0999999999999999*x[52] + 0.6*x[57] + 0.6*x[62] + 0.1*x[67] + 0.2*x[72] <= 0)
    m.Equation(0.0999999999999999*x[43] - 0.8*x[38] - 0.1*x[48] + 0.2*x[53] + 0.3*x[58] - 0.1*x[63] + 0.2*x[68]
        + 0.0999999999999999*x[73] <= 0)
    m.Equation(0.6*x[38] + 0.5*x[43] + 0.6*x[48] - 0.1*x[53] + 0.5*x[58] - 0.2*x[63] + 0.2*x[68] + 0.3*x[73] <= 0)
    m.Equation(-(0.6*x[38]) - 0.2*x[43] - 0.5*x[48] - 0.2*x[53] - 0.3*x[58] - 0.5*x[63] - 0.4*x[68] - 0.7*x[73] <= 0)
    m.Equation(0.1*x[58] - 0.9*x[38] - 0.3*x[43] - 0.5*x[48] - 0.6*x[53] + 0.1*x[63] - 0.4*x[68] - 0.3*x[73] <= 0)
    m.Equation(0.2*x[44] - 0.7*x[39] + 0.3*x[54] + 0.4*x[59] + 0.3*x[69] + 0.2*x[74] <= 0)
    m.Equation(0.8*x[39] + 0.7*x[44] + 0.8*x[49] + 0.0999999999999999*x[54] + 0.7*x[59] + 0.4*x[69] + 0.5*x[74] <= 0)
    m.Equation(-(0.4*x[39]) - 0.3*x[49] - 0.0999999999999999*x[59] - 0.3*x[64] - 0.2*x[69] - 0.5*x[74] <= 0)
    m.Equation(0.4*x[59] - 0.6*x[39] - 0.2*x[49] - 0.3*x[54] + 0.4*x[64] - 0.1*x[69] <= 0)
    m.Equation(-(1.1*x[40]) - 0.2*x[45] - 0.4*x[50] - 0.1*x[55] - 0.4*x[65] - 0.1*x[70] - 0.2*x[75] <= 0)
    m.Equation(-(0.0999999999999999*x[45]) - 0.7*x[55] - 0.0999999999999999*x[60] - 0.8*x[65] - 0.4*x[70] - 0.3*x[75] <= 0)
    m.Equation(-(0.7*x[40]) - 0.3*x[45] - 0.6*x[50] - 0.3*x[55] - 0.4*x[60] - 0.6*x[65] - 0.5*x[70] - 0.8*x[75] <= 0)
    m.Equation(-(1.5*x[40]) - 0.9*x[45] - 1.1*x[50] - 1.2*x[55] - 0.5*x[60] - 0.5*x[65] - x[70] - 0.9*x[75] <= 0)
    m.Equation(x[18] + x[19] + x[20] + x[21] == 1)
    m.Equation(x[22] + x[23] + x[24] + x[25] == 1)
    m.Equation(x[26] + x[27] + x[28] + x[29] + x[30] == 1)
    m.Equation(x[31] + x[32] + x[33] + x[34] + x[35] == 1)
    m.Minimize(5*x[36] - 10*x[37] - 15*x[38] + 9*x[39] + 5*x[40] - 3*x[41] - 18*x[42] - 23*x[43] + x[44] - 3*x[45]
        - 6*x[46] - 21*x[47] - 26*x[48] - 2*x[49] - 6*x[50] - 5*x[51] - 20*x[52] - 25*x[53] - x[54]
        - 5*x[55] - 4*x[56] - 19*x[57] - 24*x[58] - 4*x[60] - 7*x[61] - 22*x[62] - 27*x[63] - 3*x[64]
        - 7*x[65] - 5*x[66] - 20*x[67] - 25*x[68] - x[69] - 5*x[70] - 5*x[71] - 20*x[72] - 25*x[73]
        - x[74] - 5*x[75])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
