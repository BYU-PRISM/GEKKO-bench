"""hybriddynamic_fixedcc

Set:          X2, MINLPLib
Application:  Hybrid Dynamic Systems
Type:         QP, minimize
Solver size:  119 variables (0 integer), 99 equations, 0 slacks
Model:        119 variables, 99 constraints (99 equalities), 228 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; fixed variables
Reference:    1.473777778, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       hybriddynamic_fixedcc.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.1, lb=0) for _ in range(40)]
    x += [m.Var(-2) for _ in range(10)]
    x.append(m.Var(1))
    x += [m.Var(-1, lb=-1, ub=1) for _ in range(10)]
    x += [m.Var(0.1, lb=0) for _ in range(20)]
    x.append(m.Param(-2))
    x += [m.Var(-2) for _ in range(9)]
    x.append(m.Param(0))
    x += [m.Var(1) for _ in range(19)]
    x += [m.Var(0) for _ in range(10)]
    m.Equation(x[101] - x[91] == 0.2)
    m.Equation(x[102] - x[92] == 0.2)
    m.Equation(x[103] - x[93] == 0.2)
    m.Equation(x[104] - x[94] == 0.2)
    m.Equation(x[105] - x[95] == 0.2)
    m.Equation(x[106] - x[96] == 0.2)
    m.Equation(x[107] - x[97] == 0.2)
    m.Equation(x[108] - x[98] == 0.2)
    m.Equation(x[109] - x[99] == 0.2)
    m.Equation(x[110] - x[100] == 0.2)
    m.Equation(x[40] - x[81] - 0.2*x[111] == 0)
    m.Equation(x[41] - x[82] - 0.2*x[112] == 0)
    m.Equation(x[42] - x[83] - 0.2*x[113] == 0)
    m.Equation(x[43] - x[84] - 0.2*x[114] == 0)
    m.Equation(x[44] - x[85] - 0.2*x[115] == 0)
    m.Equation(x[45] - x[86] - 0.2*x[116] == 0)
    m.Equation(x[46] - x[87] - 0.2*x[117] == 0)
    m.Equation(x[47] - x[88] - 0.2*x[118] == 0)
    m.Equation(x[48] - x[89] - 0.2*x[119] == 0)
    m.Equation(x[49] - x[90] - 0.2*x[120] == 0)
    m.Equation(x[92] - x[91] == 0.2)
    m.Equation(x[93] - x[92] == 0.2)
    m.Equation(x[94] - x[93] == 0.2)
    m.Equation(x[95] - x[94] == 0.2)
    m.Equation(x[96] - x[95] == 0.2)
    m.Equation(x[97] - x[96] == 0.2)
    m.Equation(x[98] - x[97] == 0.2)
    m.Equation(x[99] - x[98] == 0.2)
    m.Equation(x[100] - x[99] == 0.2)
    m.Equation(x[82] - x[81] - 0.2*x[111] == 0)
    m.Equation(x[83] - x[82] - 0.2*x[112] == 0)
    m.Equation(x[84] - x[83] - 0.2*x[113] == 0)
    m.Equation(x[85] - x[84] - 0.2*x[114] == 0)
    m.Equation(x[86] - x[85] - 0.2*x[115] == 0)
    m.Equation(x[87] - x[86] - 0.2*x[116] == 0)
    m.Equation(x[88] - x[87] - 0.2*x[117] == 0)
    m.Equation(x[89] - x[88] - 0.2*x[118] == 0)
    m.Equation(x[90] - x[89] - 0.2*x[119] == 0)
    m.Equation(x[50] - x[90] - 0.2*x[120] == 0)
    m.Equation(x[51] + x[111] == 2)
    m.Equation(x[52] + x[112] == 2)
    m.Equation(x[53] + x[113] == 2)
    m.Equation(x[54] + x[114] == 2)
    m.Equation(x[55] + x[115] == 2)
    m.Equation(x[56] + x[116] == 2)
    m.Equation(x[57] + x[117] == 2)
    m.Equation(x[58] + x[118] == 2)
    m.Equation(x[59] + x[119] == 2)
    m.Equation(x[60] + x[120] == 2)
    m.Equation(x[40] - x[61] + x[71] == 0)
    m.Equation(x[41] - x[62] + x[72] == 0)
    m.Equation(x[42] - x[63] + x[73] == 0)
    m.Equation(x[43] - x[64] + x[74] == 0)
    m.Equation(x[44] - x[65] + x[75] == 0)
    m.Equation(x[45] - x[66] + x[76] == 0)
    m.Equation(x[46] - x[67] + x[77] == 0)
    m.Equation(x[47] - x[68] + x[78] == 0)
    m.Equation(x[48] - x[69] + x[79] == 0)
    m.Equation(x[49] - x[70] + x[80] == 0)
    m.Equation(x[0] - x[61] == 0)
    m.Equation(x[1] - x[62] == 0)
    m.Equation(x[2] - x[63] == 0)
    m.Equation(x[3] - x[64] == 0)
    m.Equation(x[4] - x[65] == 0)
    m.Equation(x[5] - x[66] == 0)
    m.Equation(x[6] - x[67] == 0)
    m.Equation(x[7] - x[68] == 0)
    m.Equation(x[8] - x[69] == 0)
    m.Equation(x[9] - x[70] == 0)
    m.Equation(x[10] - x[71] == 0)
    m.Equation(x[11] - x[72] == 0)
    m.Equation(x[12] - x[73] == 0)
    m.Equation(x[13] - x[74] == 0)
    m.Equation(x[14] - x[75] == 0)
    m.Equation(x[15] - x[76] == 0)
    m.Equation(x[16] - x[77] == 0)
    m.Equation(x[17] - x[78] == 0)
    m.Equation(x[18] - x[79] == 0)
    m.Equation(x[19] - x[80] == 0)
    m.Equation(x[20] + x[51] == 1)
    m.Equation(x[21] + x[52] == 1)
    m.Equation(x[22] + x[53] == 1)
    m.Equation(x[23] + x[54] == 1)
    m.Equation(x[24] + x[55] == 1)
    m.Equation(x[25] + x[56] == 1)
    m.Equation(x[26] + x[57] == 1)
    m.Equation(x[27] + x[58] == 1)
    m.Equation(x[28] + x[59] == 1)
    m.Equation(x[29] + x[60] == 1)
    m.Equation(x[30] - x[51] == 1)
    m.Equation(x[31] - x[52] == 1)
    m.Equation(x[32] - x[53] == 1)
    m.Equation(x[33] - x[54] == 1)
    m.Equation(x[34] - x[55] == 1)
    m.Equation(x[35] - x[56] == 1)
    m.Equation(x[36] - x[57] == 1)
    m.Equation(x[37] - x[58] == 1)
    m.Equation(x[38] - x[59] == 1)
    m.Equation(x[39] - x[60] == 1)
    m.Minimize((x[50] - 1.66666666666667)**2 + 0.2*x[40]**2 + 0.2*x[41]**2 + 0.2*x[42]**2 + 0.2*x[43]**2
        + 0.2*x[44]**2 + 0.2*x[45]**2 + 0.2*x[46]**2 + 0.2*x[47]**2 + 0.2*x[48]**2 + 0.2*x[49]**2
        + 1000*(x[30]*x[10] + x[20]*x[0] + x[31]*x[11] + x[21]*x[1] + x[32]*x[12] + x[22]*x[2] + x[33]*x[13]
        + x[23]*x[3] + x[34]*x[14] + x[24]*x[4] + x[35]*x[15] + x[25]*x[5] + x[36]*x[16] + x[26]*x[6]
        + x[37]*x[17] + x[27]*x[7] + x[38]*x[18] + x[28]*x[8] + x[39]*x[19] + x[29]*x[9]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
