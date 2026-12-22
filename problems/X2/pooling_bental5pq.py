"""pooling_bental5pq

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         NLP, minimize
Solver size:  115 variables (0 integer), 86 equations, 23 slacks
Model:        92 variables, 86 constraints (63 equalities), 438 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -3500.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       pooling_bental5pq.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1) for _ in range(12)]
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=50) for _ in range(15)]
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(3)]
    m.Equation(x[32] - x[0]*x[12] == 0)
    m.Equation(x[33] - x[0]*x[13] == 0)
    m.Equation(x[34] - x[0]*x[14] == 0)
    m.Equation(x[35] - x[0]*x[15] == 0)
    m.Equation(x[36] - x[0]*x[16] == 0)
    m.Equation(x[37] - x[1]*x[17] == 0)
    m.Equation(x[38] - x[1]*x[18] == 0)
    m.Equation(x[39] - x[1]*x[19] == 0)
    m.Equation(x[40] - x[1]*x[20] == 0)
    m.Equation(x[41] - x[1]*x[21] == 0)
    m.Equation(x[42] - x[2]*x[22] == 0)
    m.Equation(x[43] - x[2]*x[23] == 0)
    m.Equation(x[44] - x[2]*x[24] == 0)
    m.Equation(x[45] - x[2]*x[25] == 0)
    m.Equation(x[46] - x[2]*x[26] == 0)
    m.Equation(x[47] - x[3]*x[12] == 0)
    m.Equation(x[48] - x[3]*x[13] == 0)
    m.Equation(x[49] - x[3]*x[14] == 0)
    m.Equation(x[50] - x[3]*x[15] == 0)
    m.Equation(x[51] - x[3]*x[16] == 0)
    m.Equation(x[52] - x[4]*x[17] == 0)
    m.Equation(x[53] - x[4]*x[18] == 0)
    m.Equation(x[54] - x[4]*x[19] == 0)
    m.Equation(x[55] - x[4]*x[20] == 0)
    m.Equation(x[56] - x[4]*x[21] == 0)
    m.Equation(x[57] - x[5]*x[22] == 0)
    m.Equation(x[58] - x[5]*x[23] == 0)
    m.Equation(x[59] - x[5]*x[24] == 0)
    m.Equation(x[60] - x[5]*x[25] == 0)
    m.Equation(x[61] - x[5]*x[26] == 0)
    m.Equation(x[62] - x[6]*x[12] == 0)
    m.Equation(x[63] - x[6]*x[13] == 0)
    m.Equation(x[64] - x[6]*x[14] == 0)
    m.Equation(x[65] - x[6]*x[15] == 0)
    m.Equation(x[66] - x[6]*x[16] == 0)
    m.Equation(x[67] - x[7]*x[17] == 0)
    m.Equation(x[68] - x[7]*x[18] == 0)
    m.Equation(x[69] - x[7]*x[19] == 0)
    m.Equation(x[70] - x[7]*x[20] == 0)
    m.Equation(x[71] - x[7]*x[21] == 0)
    m.Equation(x[72] - x[8]*x[22] == 0)
    m.Equation(x[73] - x[8]*x[23] == 0)
    m.Equation(x[74] - x[8]*x[24] == 0)
    m.Equation(x[75] - x[8]*x[25] == 0)
    m.Equation(x[76] - x[8]*x[26] == 0)
    m.Equation(x[77] - x[9]*x[12] == 0)
    m.Equation(x[78] - x[9]*x[13] == 0)
    m.Equation(x[79] - x[9]*x[14] == 0)
    m.Equation(x[80] - x[9]*x[15] == 0)
    m.Equation(x[81] - x[9]*x[16] == 0)
    m.Equation(x[82] - x[10]*x[17] == 0)
    m.Equation(x[83] - x[10]*x[18] == 0)
    m.Equation(x[84] - x[10]*x[19] == 0)
    m.Equation(x[85] - x[10]*x[20] == 0)
    m.Equation(x[86] - x[10]*x[21] == 0)
    m.Equation(x[87] - x[11]*x[22] == 0)
    m.Equation(x[88] - x[11]*x[23] == 0)
    m.Equation(x[89] - x[11]*x[24] == 0)
    m.Equation(x[90] - x[11]*x[25] == 0)
    m.Equation(x[91] - x[11]*x[26] == 0)
    m.Equation(x[32] + x[33] + x[34] + x[35] + x[36] + x[37] + x[38] + x[39] + x[40] + x[41] + x[42] + x[43] + x[44]
        + x[45] + x[46] <= 600)
    m.Equation(x[47] + x[48] + x[49] + x[50] + x[51] + x[52] + x[53] + x[54] + x[55] + x[56] + x[57] + x[58] + x[59]
        + x[60] + x[61] <= 600)
    m.Equation(x[62] + x[63] + x[64] + x[65] + x[66] + x[67] + x[68] + x[69] + x[70] + x[71] + x[72] + x[73] + x[74]
        + x[75] + x[76] <= 50)
    m.Equation(x[77] + x[78] + x[79] + x[80] + x[81] + x[82] + x[83] + x[84] + x[85] + x[86] + x[87] + x[88] + x[89]
        + x[90] + x[91] <= 600)
    m.Equation(x[27] + x[28] + x[29] + x[30] + x[31] <= 600)
    m.Equation(x[32] + x[33] + x[34] + x[35] + x[36] + x[47] + x[48] + x[49] + x[50] + x[51] + x[62] + x[63] + x[64]
        + x[65] + x[66] + x[77] + x[78] + x[79] + x[80] + x[81] <= 600)
    m.Equation(x[37] + x[38] + x[39] + x[40] + x[41] + x[52] + x[53] + x[54] + x[55] + x[56] + x[67] + x[68] + x[69]
        + x[70] + x[71] + x[82] + x[83] + x[84] + x[85] + x[86] <= 600)
    m.Equation(x[42] + x[43] + x[44] + x[45] + x[46] + x[57] + x[58] + x[59] + x[60] + x[61] + x[72] + x[73] + x[74]
        + x[75] + x[76] + x[87] + x[88] + x[89] + x[90] + x[91] <= 600)
    m.Equation(x[27] + x[32] + x[37] + x[42] + x[47] + x[52] + x[57] + x[62] + x[67] + x[72] + x[77] + x[82] + x[87] <= 100)
    m.Equation(x[28] + x[33] + x[38] + x[43] + x[48] + x[53] + x[58] + x[63] + x[68] + x[73] + x[78] + x[83] + x[88] <= 200)
    m.Equation(x[29] + x[34] + x[39] + x[44] + x[49] + x[54] + x[59] + x[64] + x[69] + x[74] + x[79] + x[84] + x[89] <= 100)
    m.Equation(x[30] + x[35] + x[40] + x[45] + x[50] + x[55] + x[60] + x[65] + x[70] + x[75] + x[80] + x[85] + x[90] <= 100)
    m.Equation(x[31] + x[36] + x[41] + x[46] + x[51] + x[56] + x[61] + x[66] + x[71] + x[76] + x[81] + x[86] + x[91] <= 100)
    m.Equation(0.5*x[32] - 0.5*x[27] + 0.5*x[37] + 0.5*x[42] - 1.5*x[47] - 1.5*x[52] - 1.5*x[57] - 1.5*x[62]
        - 1.5*x[67] - 1.5*x[72] - x[77] - x[82] - x[87] <= 0)
    m.Equation(0.5*x[27] - x[32] - x[37] - x[42] + x[47] + x[52] + x[57] + 0.5*x[62] + 0.5*x[67] + 0.5*x[72]
        + 0.5*x[77] + 0.5*x[82] + 0.5*x[87] <= 0)
    m.Equation(0.5*x[28] + 1.5*x[33] + 1.5*x[38] + 1.5*x[43] - 0.5*x[48] - 0.5*x[53] - 0.5*x[58] - 0.5*x[63]
        - 0.5*x[68] - 0.5*x[73] <= 0)
    m.Equation(0.5*x[48] - 1.5*x[33] - 1.5*x[38] - 1.5*x[43] + 0.5*x[53] + 0.5*x[58] <= 0)
    m.Equation(x[34] + x[39] + x[44] - x[49] - x[54] - x[59] - x[64] - x[69] - x[74] - 0.5*x[79] - 0.5*x[84]
        - 0.5*x[89] <= 0)
    m.Equation(0.4*x[49] - 0.1*x[29] - 1.6*x[34] - 1.6*x[39] - 1.6*x[44] + 0.4*x[54] + 0.4*x[59] - 0.1*x[64]
        - 0.1*x[69] - 0.1*x[74] - 0.1*x[79] - 0.1*x[84] - 0.1*x[89] <= 0)
    m.Equation(x[35] + x[40] + x[45] - x[50] - x[55] - x[60] - x[65] - x[70] - x[75] - 0.5*x[80] - 0.5*x[85]
        - 0.5*x[90] <= 0)
    m.Equation(0.5*x[30] - x[35] - x[40] - x[45] + x[50] + x[55] + x[60] + 0.5*x[65] + 0.5*x[70] + 0.5*x[75]
        + 0.5*x[80] + 0.5*x[85] + 0.5*x[90] <= 0)
    m.Equation(x[36] + x[41] + x[46] - x[51] - x[56] - x[61] - x[66] - x[71] - x[76] - 0.5*x[81] - 0.5*x[86]
        - 0.5*x[91] <= 0)
    m.Equation(0.5*x[31] - x[36] - x[41] - x[46] + x[51] + x[56] + x[61] + 0.5*x[66] + 0.5*x[71] + 0.5*x[76]
        + 0.5*x[81] + 0.5*x[86] + 0.5*x[91] <= 0)
    m.Equation(x[0] + x[3] + x[6] + x[9] == 1)
    m.Equation(x[1] + x[4] + x[7] + x[10] == 1)
    m.Equation(x[2] + x[5] + x[8] + x[11] == 1)
    m.Minimize(x[48] - 8*x[27] - 5*x[28] - 9*x[29] - 6*x[30] - 4*x[31] - 12*x[32] - 9*x[33] - 13*x[34] - 10*x[35]
        - 8*x[36] - 12*x[37] - 9*x[38] - 13*x[39] - 10*x[40] - 8*x[41] - 12*x[42] - 9*x[43] - 13*x[44]
        - 10*x[45] - 8*x[46] - 2*x[47] - 3*x[49] + 2*x[51] - 2*x[52] + x[53] - 3*x[54] + 2*x[56] - 2*x[57]
        + x[58] - 3*x[59] + 2*x[61] - 3*x[62] - 4*x[64] - x[65] + x[66] - 3*x[67] - 4*x[69] - x[70]
        + x[71] - 3*x[72] - 4*x[74] - x[75] + x[76] - 6*x[77] - 3*x[78] - 7*x[79] - 4*x[80] - 2*x[81]
        - 6*x[82] - 3*x[83] - 7*x[84] - 4*x[85] - 2*x[86] - 6*x[87] - 3*x[88] - 7*x[89] - 4*x[90]
        - 2*x[91])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
