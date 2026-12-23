"""pooling_bental5stp

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         NLP, minimize
Solver size:  142 variables (0 integer), 149 equations, 23 slacks
Model:        119 variables, 149 constraints (126 equalities), 513 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -3500.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       pooling_bental5stp.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=600) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=50) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=600) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=1) for _ in range(27)]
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
    x += [m.Var(0, lb=0, ub=100) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=50) for _ in range(15)]
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=100) for _ in range(3)]
    m.Equation(x[59] - x[27]*x[12] == 0)
    m.Equation(x[60] - x[27]*x[13] == 0)
    m.Equation(x[61] - x[27]*x[14] == 0)
    m.Equation(x[62] - x[27]*x[15] == 0)
    m.Equation(x[63] - x[27]*x[16] == 0)
    m.Equation(x[64] - x[28]*x[17] == 0)
    m.Equation(x[65] - x[28]*x[18] == 0)
    m.Equation(x[66] - x[28]*x[19] == 0)
    m.Equation(x[67] - x[28]*x[20] == 0)
    m.Equation(x[68] - x[28]*x[21] == 0)
    m.Equation(x[69] - x[29]*x[22] == 0)
    m.Equation(x[70] - x[29]*x[23] == 0)
    m.Equation(x[71] - x[29]*x[24] == 0)
    m.Equation(x[72] - x[29]*x[25] == 0)
    m.Equation(x[73] - x[29]*x[26] == 0)
    m.Equation(x[74] - x[30]*x[12] == 0)
    m.Equation(x[75] - x[30]*x[13] == 0)
    m.Equation(x[76] - x[30]*x[14] == 0)
    m.Equation(x[77] - x[30]*x[15] == 0)
    m.Equation(x[78] - x[30]*x[16] == 0)
    m.Equation(x[79] - x[31]*x[17] == 0)
    m.Equation(x[80] - x[31]*x[18] == 0)
    m.Equation(x[81] - x[31]*x[19] == 0)
    m.Equation(x[82] - x[31]*x[20] == 0)
    m.Equation(x[83] - x[31]*x[21] == 0)
    m.Equation(x[84] - x[32]*x[22] == 0)
    m.Equation(x[85] - x[32]*x[23] == 0)
    m.Equation(x[86] - x[32]*x[24] == 0)
    m.Equation(x[87] - x[32]*x[25] == 0)
    m.Equation(x[88] - x[32]*x[26] == 0)
    m.Equation(x[89] - x[33]*x[12] == 0)
    m.Equation(x[90] - x[33]*x[13] == 0)
    m.Equation(x[91] - x[33]*x[14] == 0)
    m.Equation(x[92] - x[33]*x[15] == 0)
    m.Equation(x[93] - x[33]*x[16] == 0)
    m.Equation(x[94] - x[34]*x[17] == 0)
    m.Equation(x[95] - x[34]*x[18] == 0)
    m.Equation(x[96] - x[34]*x[19] == 0)
    m.Equation(x[97] - x[34]*x[20] == 0)
    m.Equation(x[98] - x[34]*x[21] == 0)
    m.Equation(x[99] - x[35]*x[22] == 0)
    m.Equation(x[100] - x[35]*x[23] == 0)
    m.Equation(x[101] - x[35]*x[24] == 0)
    m.Equation(x[102] - x[35]*x[25] == 0)
    m.Equation(x[103] - x[35]*x[26] == 0)
    m.Equation(x[104] - x[36]*x[12] == 0)
    m.Equation(x[105] - x[36]*x[13] == 0)
    m.Equation(x[106] - x[36]*x[14] == 0)
    m.Equation(x[107] - x[36]*x[15] == 0)
    m.Equation(x[108] - x[36]*x[16] == 0)
    m.Equation(x[109] - x[37]*x[17] == 0)
    m.Equation(x[110] - x[37]*x[18] == 0)
    m.Equation(x[111] - x[37]*x[19] == 0)
    m.Equation(x[112] - x[37]*x[20] == 0)
    m.Equation(x[113] - x[37]*x[21] == 0)
    m.Equation(x[114] - x[38]*x[22] == 0)
    m.Equation(x[115] - x[38]*x[23] == 0)
    m.Equation(x[116] - x[38]*x[24] == 0)
    m.Equation(x[117] - x[38]*x[25] == 0)
    m.Equation(x[118] - x[38]*x[26] == 0)
    m.Equation(x[59] - x[39]*x[0] == 0)
    m.Equation(x[60] - x[40]*x[0] == 0)
    m.Equation(x[61] - x[41]*x[0] == 0)
    m.Equation(x[62] - x[42]*x[0] == 0)
    m.Equation(x[63] - x[43]*x[0] == 0)
    m.Equation(x[64] - x[44]*x[1] == 0)
    m.Equation(x[65] - x[45]*x[1] == 0)
    m.Equation(x[66] - x[46]*x[1] == 0)
    m.Equation(x[67] - x[47]*x[1] == 0)
    m.Equation(x[68] - x[48]*x[1] == 0)
    m.Equation(x[69] - x[49]*x[2] == 0)
    m.Equation(x[70] - x[50]*x[2] == 0)
    m.Equation(x[71] - x[51]*x[2] == 0)
    m.Equation(x[72] - x[52]*x[2] == 0)
    m.Equation(x[73] - x[53]*x[2] == 0)
    m.Equation(x[74] - x[39]*x[3] == 0)
    m.Equation(x[75] - x[40]*x[3] == 0)
    m.Equation(x[76] - x[41]*x[3] == 0)
    m.Equation(x[77] - x[42]*x[3] == 0)
    m.Equation(x[78] - x[43]*x[3] == 0)
    m.Equation(x[79] - x[44]*x[4] == 0)
    m.Equation(x[80] - x[45]*x[4] == 0)
    m.Equation(x[81] - x[46]*x[4] == 0)
    m.Equation(x[82] - x[47]*x[4] == 0)
    m.Equation(x[83] - x[48]*x[4] == 0)
    m.Equation(x[84] - x[49]*x[5] == 0)
    m.Equation(x[85] - x[50]*x[5] == 0)
    m.Equation(x[86] - x[51]*x[5] == 0)
    m.Equation(x[87] - x[52]*x[5] == 0)
    m.Equation(x[88] - x[53]*x[5] == 0)
    m.Equation(x[89] - x[39]*x[6] == 0)
    m.Equation(x[90] - x[40]*x[6] == 0)
    m.Equation(x[91] - x[41]*x[6] == 0)
    m.Equation(x[92] - x[42]*x[6] == 0)
    m.Equation(x[93] - x[43]*x[6] == 0)
    m.Equation(x[94] - x[44]*x[7] == 0)
    m.Equation(x[95] - x[45]*x[7] == 0)
    m.Equation(x[96] - x[46]*x[7] == 0)
    m.Equation(x[97] - x[47]*x[7] == 0)
    m.Equation(x[98] - x[48]*x[7] == 0)
    m.Equation(x[99] - x[49]*x[8] == 0)
    m.Equation(x[100] - x[50]*x[8] == 0)
    m.Equation(x[101] - x[51]*x[8] == 0)
    m.Equation(x[102] - x[52]*x[8] == 0)
    m.Equation(x[103] - x[53]*x[8] == 0)
    m.Equation(x[104] - x[39]*x[9] == 0)
    m.Equation(x[105] - x[40]*x[9] == 0)
    m.Equation(x[106] - x[41]*x[9] == 0)
    m.Equation(x[107] - x[42]*x[9] == 0)
    m.Equation(x[108] - x[43]*x[9] == 0)
    m.Equation(x[109] - x[44]*x[10] == 0)
    m.Equation(x[110] - x[45]*x[10] == 0)
    m.Equation(x[111] - x[46]*x[10] == 0)
    m.Equation(x[112] - x[47]*x[10] == 0)
    m.Equation(x[113] - x[48]*x[10] == 0)
    m.Equation(x[114] - x[49]*x[11] == 0)
    m.Equation(x[115] - x[50]*x[11] == 0)
    m.Equation(x[116] - x[51]*x[11] == 0)
    m.Equation(x[117] - x[52]*x[11] == 0)
    m.Equation(x[118] - x[53]*x[11] == 0)
    m.Equation(x[59] + x[60] + x[61] + x[62] + x[63] + x[64] + x[65] + x[66] + x[67] + x[68] + x[69] + x[70] + x[71]
        + x[72] + x[73] <= 600)
    m.Equation(x[74] + x[75] + x[76] + x[77] + x[78] + x[79] + x[80] + x[81] + x[82] + x[83] + x[84] + x[85] + x[86]
        + x[87] + x[88] <= 600)
    m.Equation(x[89] + x[90] + x[91] + x[92] + x[93] + x[94] + x[95] + x[96] + x[97] + x[98] + x[99] + x[100] + x[101]
        + x[102] + x[103] <= 50)
    m.Equation(x[104] + x[105] + x[106] + x[107] + x[108] + x[109] + x[110] + x[111] + x[112] + x[113] + x[114]
        + x[115] + x[116] + x[117] + x[118] <= 600)
    m.Equation(x[54] + x[55] + x[56] + x[57] + x[58] <= 600)
    m.Equation(x[59] + x[60] + x[61] + x[62] + x[63] + x[74] + x[75] + x[76] + x[77] + x[78] + x[89] + x[90] + x[91]
        + x[92] + x[93] + x[104] + x[105] + x[106] + x[107] + x[108] <= 600)
    m.Equation(x[64] + x[65] + x[66] + x[67] + x[68] + x[79] + x[80] + x[81] + x[82] + x[83] + x[94] + x[95] + x[96]
        + x[97] + x[98] + x[109] + x[110] + x[111] + x[112] + x[113] <= 600)
    m.Equation(x[69] + x[70] + x[71] + x[72] + x[73] + x[84] + x[85] + x[86] + x[87] + x[88] + x[99] + x[100] + x[101]
        + x[102] + x[103] + x[114] + x[115] + x[116] + x[117] + x[118] <= 600)
    m.Equation(x[54] + x[59] + x[64] + x[69] + x[74] + x[79] + x[84] + x[89] + x[94] + x[99] + x[104] + x[109]
        + x[114] <= 100)
    m.Equation(x[55] + x[60] + x[65] + x[70] + x[75] + x[80] + x[85] + x[90] + x[95] + x[100] + x[105] + x[110]
        + x[115] <= 200)
    m.Equation(x[56] + x[61] + x[66] + x[71] + x[76] + x[81] + x[86] + x[91] + x[96] + x[101] + x[106] + x[111]
        + x[116] <= 100)
    m.Equation(x[57] + x[62] + x[67] + x[72] + x[77] + x[82] + x[87] + x[92] + x[97] + x[102] + x[107] + x[112]
        + x[117] <= 100)
    m.Equation(x[58] + x[63] + x[68] + x[73] + x[78] + x[83] + x[88] + x[93] + x[98] + x[103] + x[108] + x[113]
        + x[118] <= 100)
    m.Equation(0.5*x[59] - 0.5*x[54] + 0.5*x[64] + 0.5*x[69] - 1.5*x[74] - 1.5*x[79] - 1.5*x[84] - 1.5*x[89]
        - 1.5*x[94] - 1.5*x[99] - x[104] - x[109] - x[114] <= 0)
    m.Equation(0.5*x[54] - x[59] - x[64] - x[69] + x[74] + x[79] + x[84] + 0.5*x[89] + 0.5*x[94] + 0.5*x[99]
        + 0.5*x[104] + 0.5*x[109] + 0.5*x[114] <= 0)
    m.Equation(0.5*x[55] + 1.5*x[60] + 1.5*x[65] + 1.5*x[70] - 0.5*x[75] - 0.5*x[80] - 0.5*x[85] - 0.5*x[90]
        - 0.5*x[95] - 0.5*x[100] <= 0)
    m.Equation(0.5*x[75] - 1.5*x[60] - 1.5*x[65] - 1.5*x[70] + 0.5*x[80] + 0.5*x[85] <= 0)
    m.Equation(x[61] + x[66] + x[71] - x[76] - x[81] - x[86] - x[91] - x[96] - x[101] - 0.5*x[106] - 0.5*x[111]
        - 0.5*x[116] <= 0)
    m.Equation(0.4*x[76] - 0.1*x[56] - 1.6*x[61] - 1.6*x[66] - 1.6*x[71] + 0.4*x[81] + 0.4*x[86] - 0.1*x[91]
        - 0.1*x[96] - 0.1*x[101] - 0.1*x[106] - 0.1*x[111] - 0.1*x[116] <= 0)
    m.Equation(x[62] + x[67] + x[72] - x[77] - x[82] - x[87] - x[92] - x[97] - x[102] - 0.5*x[107] - 0.5*x[112]
        - 0.5*x[117] <= 0)
    m.Equation(0.5*x[57] - x[62] - x[67] - x[72] + x[77] + x[82] + x[87] + 0.5*x[92] + 0.5*x[97] + 0.5*x[102]
        + 0.5*x[107] + 0.5*x[112] + 0.5*x[117] <= 0)
    m.Equation(x[63] + x[68] + x[73] - x[78] - x[83] - x[88] - x[93] - x[98] - x[103] - 0.5*x[108] - 0.5*x[113]
        - 0.5*x[118] <= 0)
    m.Equation(0.5*x[58] - x[63] - x[68] - x[73] + x[78] + x[83] + x[88] + 0.5*x[93] + 0.5*x[98] + 0.5*x[103]
        + 0.5*x[108] + 0.5*x[113] + 0.5*x[118] <= 0)
    m.Equation(x[27] + x[30] + x[33] + x[36] == 1)
    m.Equation(x[28] + x[31] + x[34] + x[37] == 1)
    m.Equation(x[29] + x[32] + x[35] + x[38] == 1)
    m.Equation(x[39] + x[40] + x[41] + x[42] + x[43] == 1)
    m.Equation(x[44] + x[45] + x[46] + x[47] + x[48] == 1)
    m.Equation(x[49] + x[50] + x[51] + x[52] + x[53] == 1)
    m.Minimize(x[75] - 8*x[54] - 5*x[55] - 9*x[56] - 6*x[57] - 4*x[58] - 12*x[59] - 9*x[60] - 13*x[61] - 10*x[62]
        - 8*x[63] - 12*x[64] - 9*x[65] - 13*x[66] - 10*x[67] - 8*x[68] - 12*x[69] - 9*x[70] - 13*x[71]
        - 10*x[72] - 8*x[73] - 2*x[74] - 3*x[76] + 2*x[78] - 2*x[79] + x[80] - 3*x[81] + 2*x[83] - 2*x[84]
        + x[85] - 3*x[86] + 2*x[88] - 3*x[89] - 4*x[91] - x[92] + x[93] - 3*x[94] - 4*x[96] - x[97]
        + x[98] - 3*x[99] - 4*x[101] - x[102] + x[103] - 6*x[104] - 3*x[105] - 7*x[106] - 4*x[107]
        - 2*x[108] - 6*x[109] - 3*x[110] - 7*x[111] - 4*x[112] - 2*x[113] - 6*x[114] - 3*x[115] - 7*x[116]
        - 4*x[117] - 2*x[118])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
