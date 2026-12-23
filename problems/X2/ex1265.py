"""ex1265

Set:          X2, MINLPLib
Application:  Trim loss minimization problem
Type:         MINLP, minimize
Solver size:  174 variables (100 integer), 74 equations, 44 slacks
Model:        130 variables, 74 constraints (30 equalities), 296 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    10.3, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex1265.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=5) for _ in range(25)]
    x.append(m.Var(0, lb=0, ub=15))
    x.append(m.Var(0, lb=0, ub=12))
    x.append(m.Var(0, lb=0, ub=9))
    x += [m.Var(0, lb=0, ub=6) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(100)]
    m.Equation(x[25]*x[0] + x[26]*x[1] + x[27]*x[2] + x[28]*x[3] + x[29]*x[4] >= 12)
    m.Equation(x[25]*x[5] + x[26]*x[6] + x[27]*x[7] + x[28]*x[8] + x[29]*x[9] >= 6)
    m.Equation(x[25]*x[10] + x[26]*x[11] + x[27]*x[12] + x[28]*x[13] + x[29]*x[14] >= 15)
    m.Equation(x[25]*x[15] + x[26]*x[16] + x[27]*x[17] + x[28]*x[18] + x[29]*x[19] >= 6)
    m.Equation(x[25]*x[20] + x[26]*x[21] + x[27]*x[22] + x[28]*x[23] + x[29]*x[24] >= 9)
    m.Equation(1800*x[105] - 330*x[0] - 360*x[5] - 370*x[10] - 415*x[15] - 435*x[20] <= 0)
    m.Equation(1800*x[106] - 330*x[1] - 360*x[6] - 370*x[11] - 415*x[16] - 435*x[21] <= 0)
    m.Equation(1800*x[107] - 330*x[2] - 360*x[7] - 370*x[12] - 415*x[17] - 435*x[22] <= 0)
    m.Equation(1800*x[108] - 330*x[3] - 360*x[8] - 370*x[13] - 415*x[18] - 435*x[23] <= 0)
    m.Equation(1800*x[109] - 330*x[4] - 360*x[9] - 370*x[14] - 415*x[19] - 435*x[24] <= 0)
    m.Equation(330*x[0] + 360*x[5] + 370*x[10] + 415*x[15] + 435*x[20] - 2000*x[105] <= 0)
    m.Equation(330*x[1] + 360*x[6] + 370*x[11] + 415*x[16] + 435*x[21] - 2000*x[106] <= 0)
    m.Equation(330*x[2] + 360*x[7] + 370*x[12] + 415*x[17] + 435*x[22] - 2000*x[107] <= 0)
    m.Equation(330*x[3] + 360*x[8] + 370*x[13] + 415*x[18] + 435*x[23] - 2000*x[108] <= 0)
    m.Equation(330*x[4] + 360*x[9] + 370*x[14] + 415*x[19] + 435*x[24] - 2000*x[109] <= 0)
    m.Equation(x[105] - x[0] - x[5] - x[10] - x[15] - x[20] <= 0)
    m.Equation(x[106] - x[1] - x[6] - x[11] - x[16] - x[21] <= 0)
    m.Equation(x[107] - x[2] - x[7] - x[12] - x[17] - x[22] <= 0)
    m.Equation(x[108] - x[3] - x[8] - x[13] - x[18] - x[23] <= 0)
    m.Equation(x[109] - x[4] - x[9] - x[14] - x[19] - x[24] <= 0)
    m.Equation(x[0] + x[5] + x[10] + x[15] + x[20] - 5*x[105] <= 0)
    m.Equation(x[1] + x[6] + x[11] + x[16] + x[21] - 5*x[106] <= 0)
    m.Equation(x[2] + x[7] + x[12] + x[17] + x[22] - 5*x[107] <= 0)
    m.Equation(x[3] + x[8] + x[13] + x[18] + x[23] - 5*x[108] <= 0)
    m.Equation(x[4] + x[9] + x[14] + x[19] + x[24] - 5*x[109] <= 0)
    m.Equation(x[105] - x[25] <= 0)
    m.Equation(x[106] - x[26] <= 0)
    m.Equation(x[107] - x[27] <= 0)
    m.Equation(x[108] - x[28] <= 0)
    m.Equation(x[109] - x[29] <= 0)
    m.Equation(x[25] - 15*x[105] <= 0)
    m.Equation(x[26] - 12*x[106] <= 0)
    m.Equation(x[27] - 9*x[107] <= 0)
    m.Equation(x[28] - 6*x[108] <= 0)
    m.Equation(x[29] - 6*x[109] <= 0)
    m.Equation(x[25] + x[26] + x[27] + x[28] + x[29] >= 10)
    m.Equation(x[106] - x[105] <= 0)
    m.Equation(x[107] - x[106] <= 0)
    m.Equation(x[108] - x[107] <= 0)
    m.Equation(x[109] - x[108] <= 0)
    m.Equation(x[26] - x[25] <= 0)
    m.Equation(x[27] - x[26] <= 0)
    m.Equation(x[28] - x[27] <= 0)
    m.Equation(x[29] - x[28] <= 0)
    m.Equation(x[0] - x[30] - 2*x[31] - 4*x[32] == 0)
    m.Equation(x[1] - x[33] - 2*x[34] - 4*x[35] == 0)
    m.Equation(x[2] - x[36] - 2*x[37] - 4*x[38] == 0)
    m.Equation(x[3] - x[39] - 2*x[40] - 4*x[41] == 0)
    m.Equation(x[4] - x[42] - 2*x[43] - 4*x[44] == 0)
    m.Equation(x[5] - x[45] - 2*x[46] - 4*x[47] == 0)
    m.Equation(x[6] - x[48] - 2*x[49] - 4*x[50] == 0)
    m.Equation(x[7] - x[51] - 2*x[52] - 4*x[53] == 0)
    m.Equation(x[8] - x[54] - 2*x[55] - 4*x[56] == 0)
    m.Equation(x[9] - x[57] - 2*x[58] - 4*x[59] == 0)
    m.Equation(x[10] - x[60] - 2*x[61] - 4*x[62] == 0)
    m.Equation(x[11] - x[63] - 2*x[64] - 4*x[65] == 0)
    m.Equation(x[12] - x[66] - 2*x[67] - 4*x[68] == 0)
    m.Equation(x[13] - x[69] - 2*x[70] - 4*x[71] == 0)
    m.Equation(x[14] - x[72] - 2*x[73] - 4*x[74] == 0)
    m.Equation(x[15] - x[75] - 2*x[76] - 4*x[77] == 0)
    m.Equation(x[16] - x[78] - 2*x[79] - 4*x[80] == 0)
    m.Equation(x[17] - x[81] - 2*x[82] - 4*x[83] == 0)
    m.Equation(x[18] - x[84] - 2*x[85] - 4*x[86] == 0)
    m.Equation(x[19] - x[87] - 2*x[88] - 4*x[89] == 0)
    m.Equation(x[20] - x[90] - 2*x[91] - 4*x[92] == 0)
    m.Equation(x[21] - x[93] - 2*x[94] - 4*x[95] == 0)
    m.Equation(x[22] - x[96] - 2*x[97] - 4*x[98] == 0)
    m.Equation(x[23] - x[99] - 2*x[100] - 4*x[101] == 0)
    m.Equation(x[24] - x[102] - 2*x[103] - 4*x[104] == 0)
    m.Equation(x[25] - x[110] - 2*x[111] - 4*x[112] - 8*x[113] == 0)
    m.Equation(x[26] - x[114] - 2*x[115] - 4*x[116] - 8*x[117] == 0)
    m.Equation(x[27] - x[118] - 2*x[119] - 4*x[120] - 8*x[121] == 0)
    m.Equation(x[28] - x[122] - 2*x[123] - 4*x[124] - 8*x[125] == 0)
    m.Equation(x[29] - x[126] - 2*x[127] - 4*x[128] - 8*x[129] == 0)
    m.Minimize(x[25] + x[26] + x[27] + x[28] + x[29] + 0.1*x[105] + 0.2*x[106] + 0.3*x[107] + 0.4*x[108] + 0.5*x[109])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
