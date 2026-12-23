"""hybriddynamic_varcc

Set:          X2, MINLPLib
Application:  Hybrid Dynamic Systems
Type:         NLP, minimize
Solver size:  149 variables (0 integer), 110 equations, 0 slacks
Model:        149 variables, 110 constraints (110 equalities), 287 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints; fixed variables
Reference:    1.536415161, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       hybriddynamic_varcc.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.2, lb=0.16, ub=0.24) for _ in range(10)]
    x += [m.Var(0) for _ in range(10)]
    x += [m.Var(0.1, lb=0) for _ in range(40)]
    x += [m.Var(-2) for _ in range(10)]
    x.append(m.Var(1))
    x += [m.Var(-1, lb=-1, ub=1) for _ in range(10)]
    x += [m.Var(0.1, lb=0) for _ in range(40)]
    x.append(m.Param(-2))
    x += [m.Var(-2) for _ in range(9)]
    x.append(m.Param(0))
    x += [m.Var(1) for _ in range(19)]
    m.Equation(x[60] - x[121] - x[0]*x[10] == 0)
    m.Equation(x[61] - x[122] - x[1]*x[11] == 0)
    m.Equation(x[62] - x[123] - x[2]*x[12] == 0)
    m.Equation(x[63] - x[124] - x[3]*x[13] == 0)
    m.Equation(x[64] - x[125] - x[4]*x[14] == 0)
    m.Equation(x[65] - x[126] - x[5]*x[15] == 0)
    m.Equation(x[66] - x[127] - x[6]*x[16] == 0)
    m.Equation(x[67] - x[128] - x[7]*x[17] == 0)
    m.Equation(x[68] - x[129] - x[8]*x[18] == 0)
    m.Equation(x[69] - x[130] - x[9]*x[19] == 0)
    m.Equation(x[122] - x[121] - x[0]*x[10] == 0)
    m.Equation(x[123] - x[122] - x[1]*x[11] == 0)
    m.Equation(x[124] - x[123] - x[2]*x[12] == 0)
    m.Equation(x[125] - x[124] - x[3]*x[13] == 0)
    m.Equation(x[126] - x[125] - x[4]*x[14] == 0)
    m.Equation(x[127] - x[126] - x[5]*x[15] == 0)
    m.Equation(x[128] - x[127] - x[6]*x[16] == 0)
    m.Equation(x[129] - x[128] - x[7]*x[17] == 0)
    m.Equation(x[130] - x[129] - x[8]*x[18] == 0)
    m.Equation(x[70] - x[130] - x[9]*x[19] == 0)
    m.Equation(x[141] - x[0] - x[131] == 0)
    m.Equation(x[142] - x[1] - x[132] == 0)
    m.Equation(x[143] - x[2] - x[133] == 0)
    m.Equation(x[144] - x[3] - x[134] == 0)
    m.Equation(x[145] - x[4] - x[135] == 0)
    m.Equation(x[146] - x[5] - x[136] == 0)
    m.Equation(x[147] - x[6] - x[137] == 0)
    m.Equation(x[148] - x[7] - x[138] == 0)
    m.Equation(x[149] - x[8] - x[139] == 0)
    m.Equation(x[150] - x[9] - x[140] == 0)
    m.Equation(x[132] - x[0] - x[131] == 0)
    m.Equation(x[133] - x[1] - x[132] == 0)
    m.Equation(x[134] - x[2] - x[133] == 0)
    m.Equation(x[135] - x[3] - x[134] == 0)
    m.Equation(x[136] - x[4] - x[135] == 0)
    m.Equation(x[137] - x[5] - x[136] == 0)
    m.Equation(x[138] - x[6] - x[137] == 0)
    m.Equation(x[139] - x[7] - x[138] == 0)
    m.Equation(x[140] - x[8] - x[139] == 0)
    m.Equation(x[10] + x[71] == 2)
    m.Equation(x[11] + x[72] == 2)
    m.Equation(x[12] + x[73] == 2)
    m.Equation(x[13] + x[74] == 2)
    m.Equation(x[14] + x[75] == 2)
    m.Equation(x[15] + x[76] == 2)
    m.Equation(x[16] + x[77] == 2)
    m.Equation(x[17] + x[78] == 2)
    m.Equation(x[18] + x[79] == 2)
    m.Equation(x[19] + x[80] == 2)
    m.Equation(x[60] - x[81] + x[91] == 0)
    m.Equation(x[61] - x[82] + x[92] == 0)
    m.Equation(x[62] - x[83] + x[93] == 0)
    m.Equation(x[63] - x[84] + x[94] == 0)
    m.Equation(x[64] - x[85] + x[95] == 0)
    m.Equation(x[65] - x[86] + x[96] == 0)
    m.Equation(x[66] - x[87] + x[97] == 0)
    m.Equation(x[67] - x[88] + x[98] == 0)
    m.Equation(x[68] - x[89] + x[99] == 0)
    m.Equation(x[69] - x[90] + x[100] == 0)
    m.Equation(x[111] - x[101] + x[121] == 0)
    m.Equation(x[112] - x[102] + x[122] == 0)
    m.Equation(x[113] - x[103] + x[123] == 0)
    m.Equation(x[114] - x[104] + x[124] == 0)
    m.Equation(x[115] - x[105] + x[125] == 0)
    m.Equation(x[116] - x[106] + x[126] == 0)
    m.Equation(x[117] - x[107] + x[127] == 0)
    m.Equation(x[118] - x[108] + x[128] == 0)
    m.Equation(x[119] - x[109] + x[129] == 0)
    m.Equation(x[120] - x[110] + x[130] == 0)
    m.Equation(x[20] - x[81] - x[101] == 0)
    m.Equation(x[21] - x[82] - x[102] == 0)
    m.Equation(x[22] - x[83] - x[103] == 0)
    m.Equation(x[23] - x[84] - x[104] == 0)
    m.Equation(x[24] - x[85] - x[105] == 0)
    m.Equation(x[25] - x[86] - x[106] == 0)
    m.Equation(x[26] - x[87] - x[107] == 0)
    m.Equation(x[27] - x[88] - x[108] == 0)
    m.Equation(x[28] - x[89] - x[109] == 0)
    m.Equation(x[29] - x[90] - x[110] == 0)
    m.Equation(x[30] - x[91] - x[111] == 0)
    m.Equation(x[31] - x[92] - x[112] == 0)
    m.Equation(x[32] - x[93] - x[113] == 0)
    m.Equation(x[33] - x[94] - x[114] == 0)
    m.Equation(x[34] - x[95] - x[115] == 0)
    m.Equation(x[35] - x[96] - x[116] == 0)
    m.Equation(x[36] - x[97] - x[117] == 0)
    m.Equation(x[37] - x[98] - x[118] == 0)
    m.Equation(x[38] - x[99] - x[119] == 0)
    m.Equation(x[39] - x[100] - x[120] == 0)
    m.Equation(x[40] + x[71] == 1)
    m.Equation(x[41] + x[72] == 1)
    m.Equation(x[42] + x[73] == 1)
    m.Equation(x[43] + x[74] == 1)
    m.Equation(x[44] + x[75] == 1)
    m.Equation(x[45] + x[76] == 1)
    m.Equation(x[46] + x[77] == 1)
    m.Equation(x[47] + x[78] == 1)
    m.Equation(x[48] + x[79] == 1)
    m.Equation(x[49] + x[80] == 1)
    m.Equation(x[50] - x[71] == 1)
    m.Equation(x[51] - x[72] == 1)
    m.Equation(x[52] - x[73] == 1)
    m.Equation(x[53] - x[74] == 1)
    m.Equation(x[54] - x[75] == 1)
    m.Equation(x[55] - x[76] == 1)
    m.Equation(x[56] - x[77] == 1)
    m.Equation(x[57] - x[78] == 1)
    m.Equation(x[58] - x[79] == 1)
    m.Equation(x[59] - x[80] == 1)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] == 2)
    m.Minimize((x[70] - 1.66666666666667)**2 + x[60]**2*x[0] + x[61]**2*x[1] + x[62]**2*x[2] + x[63]**2*x[3]
        + x[64]**2*x[4] + x[65]**2*x[5] + x[66]**2*x[6] + x[67]**2*x[7] + x[68]**2*x[8] + x[69]**2*x[9]
        + 1000*(x[50]*x[30] + x[40]*x[20] + x[51]*x[31] + x[41]*x[21] + x[52]*x[32] + x[42]*x[22] + x[53]*x[33]
        + x[43]*x[23] + x[54]*x[34] + x[44]*x[24] + x[55]*x[35] + x[45]*x[25] + x[56]*x[36] + x[46]*x[26]
        + x[57]*x[37] + x[47]*x[27] + x[58]*x[38] + x[48]*x[28] + x[59]*x[39] + x[49]*x[29]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
