"""QSCAGR7

Set:          Q1, Maros-Meszaros convex QP
Application:  Netlib LP with an added convex quadratic objective
Type:         QP, minimize
Solver size:  185 variables (0 integer), 129 equations, 45 slacks
Model:        140 variables, 129 constraints (84 equalities), 603 linear or quadratic nonzeros
Features:     convex
Reference:    26865948.589, best known (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       QSCAGR7.QPS
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(140)]
    m.Equation(x[0] + x[1] == 158)
    m.Equation(x[2] + x[3] == 158)
    m.Equation(x[1] - x[4] == 0)
    m.Equation(x[2] - x[5] == 0)
    m.Equation(1.5*x[7] - 0.4*x[1] - 0.4*x[2] - 1.7*x[4] - 1.7*x[5] + x[10] == 3092.96)
    m.Equation(x[7] <= 2566.67)
    m.Equation(x[6] + x[7] + x[8] + x[9] + x[12] == 6900)
    m.Equation(x[12] <= 1600)
    m.Equation(x[8] + x[9] >= 800)
    m.Equation(x[4] - x[13] - x[14] == 0)
    m.Equation(x[5] - x[15] == 0)
    m.Equation(-x[16] == -375.2)
    m.Equation(0.2*x[6] - 0.245*x[4] - 0.245*x[5] - x[17] == -92.12)
    m.Equation(1.2*x[8] - x[18] == -684)
    m.Equation(x[9] - 0.5*x[1] - 0.5*x[2] - 1.4*x[4] - 1.4*x[5] + x[11] - x[19] == -150)
    m.Equation(x[20] - 0.5*x[16] + x[21] == 0)
    m.Equation(x[22] - 0.5*x[16] + x[23] == 0)
    m.Equation(x[21] - x[24] == 0)
    m.Equation(x[22] - x[25] == 0)
    m.Equation(x[17] <= 1800)
    m.Equation(x[18] <= 2400)
    m.Equation(x[19] <= 1200)
    m.Equation(1.5*x[27] - 0.48*x[13] - 0.48*x[14] - 0.48*x[15] - 9.32*x[16] - 0.4*x[21] - 0.4*x[22] - 1.7*x[24]
        - 1.7*x[25] + x[30] == 0)
    m.Equation(x[27] <= 2566.67)
    m.Equation(x[26] + x[27] + x[28] + x[29] + x[32] == 6900)
    m.Equation(x[32] <= 1600)
    m.Equation(x[28] + x[29] >= 800)
    m.Equation(x[24] - x[33] - x[34] == 0)
    m.Equation(x[25] - x[35] == 0)
    m.Equation(x[14] + 0.7*x[16] - x[36] == 0)
    m.Equation(x[17] - 0.49*x[13] - 0.49*x[14] - 0.49*x[15] - 0.56*x[16] - 0.245*x[24] - 0.245*x[25] + 0.2*x[26]
        - x[37] == 0)
    m.Equation(x[18] - x[16] + 1.2*x[28] - x[38] == 0)
    m.Equation(x[19] - 0.5*x[21] - 0.5*x[22] - 1.4*x[24] - 1.4*x[25] + x[29] + x[31] - x[39] == 0)
    m.Equation(x[16] - x[36] <= 0)
    m.Equation(x[40] - 0.5*x[36] + x[41] == 0)
    m.Equation(x[42] - 0.5*x[36] + x[43] == 0)
    m.Equation(x[41] - x[44] == 0)
    m.Equation(x[42] - x[45] == 0)
    m.Equation(x[37] <= 1800)
    m.Equation(x[38] <= 2400)
    m.Equation(x[39] <= 1200)
    m.Equation(1.5*x[47] - 0.48*x[33] - 0.48*x[34] - 0.48*x[35] - 9.32*x[36] - 0.4*x[41] - 0.4*x[42] - 1.7*x[44]
        - 1.7*x[45] + x[50] == 0)
    m.Equation(x[47] <= 2566.67)
    m.Equation(x[46] + x[47] + x[48] + x[49] + x[52] == 6900)
    m.Equation(x[52] <= 1600)
    m.Equation(x[48] + x[49] >= 800)
    m.Equation(x[44] - x[53] - x[54] == 0)
    m.Equation(x[45] - x[55] == 0)
    m.Equation(x[34] + 0.7*x[36] - x[56] == 0)
    m.Equation(x[37] - 0.49*x[33] - 0.49*x[34] - 0.49*x[35] - 0.56*x[36] - 0.245*x[44] - 0.245*x[45] + 0.2*x[46]
        - x[57] == 0)
    m.Equation(x[38] - x[36] + 1.2*x[48] - x[58] == 0)
    m.Equation(x[39] - 0.5*x[41] - 0.5*x[42] - 1.4*x[44] - 1.4*x[45] + x[49] + x[51] - x[59] == 0)
    m.Equation(x[36] - x[56] <= 0)
    m.Equation(x[60] - 0.5*x[56] + x[61] == 0)
    m.Equation(x[62] - 0.5*x[56] + x[63] == 0)
    m.Equation(x[61] - x[64] == 0)
    m.Equation(x[62] - x[65] == 0)
    m.Equation(x[57] <= 1800)
    m.Equation(x[58] <= 2400)
    m.Equation(x[59] <= 1200)
    m.Equation(1.5*x[67] - 0.48*x[53] - 0.48*x[54] - 0.48*x[55] - 9.32*x[56] - 0.4*x[61] - 0.4*x[62] - 1.7*x[64]
        - 1.7*x[65] + x[70] == 0)
    m.Equation(x[67] <= 2566.67)
    m.Equation(x[66] + x[67] + x[68] + x[69] + x[72] == 6900)
    m.Equation(x[72] <= 1600)
    m.Equation(x[68] + x[69] >= 800)
    m.Equation(x[64] - x[73] - x[74] == 0)
    m.Equation(x[65] - x[75] == 0)
    m.Equation(x[54] + 0.7*x[56] - x[76] == 0)
    m.Equation(x[57] - 0.49*x[53] - 0.49*x[54] - 0.49*x[55] - 0.56*x[56] - 0.245*x[64] - 0.245*x[65] + 0.2*x[66]
        - x[77] == 0)
    m.Equation(x[58] - x[56] + 1.2*x[68] - x[78] == 0)
    m.Equation(x[59] - 0.5*x[61] - 0.5*x[62] - 1.4*x[64] - 1.4*x[65] + x[69] + x[71] - x[79] == 0)
    m.Equation(x[56] - x[76] <= 0)
    m.Equation(x[80] - 0.5*x[76] + x[81] == 0)
    m.Equation(x[82] - 0.5*x[76] + x[83] == 0)
    m.Equation(x[81] - x[84] == 0)
    m.Equation(x[82] - x[85] == 0)
    m.Equation(x[77] <= 1800)
    m.Equation(x[78] <= 2400)
    m.Equation(x[79] <= 1200)
    m.Equation(1.5*x[87] - 0.48*x[73] - 0.48*x[74] - 0.48*x[75] - 9.32*x[76] - 0.4*x[81] - 0.4*x[82] - 1.7*x[84]
        - 1.7*x[85] + x[90] == 0)
    m.Equation(x[87] <= 2566.67)
    m.Equation(x[86] + x[87] + x[88] + x[89] + x[92] == 6900)
    m.Equation(x[92] <= 1600)
    m.Equation(x[88] + x[89] >= 800)
    m.Equation(x[84] - x[93] - x[94] == 0)
    m.Equation(x[85] - x[95] == 0)
    m.Equation(x[74] + 0.7*x[76] - x[96] == 0)
    m.Equation(x[77] - 0.49*x[73] - 0.49*x[74] - 0.49*x[75] - 0.56*x[76] - 0.245*x[84] - 0.245*x[85] + 0.2*x[86]
        - x[97] == 0)
    m.Equation(x[78] - x[76] + 1.2*x[88] - x[98] == 0)
    m.Equation(x[79] - 0.5*x[81] - 0.5*x[82] - 1.4*x[84] - 1.4*x[85] + x[89] + x[91] - x[99] == 0)
    m.Equation(x[76] - x[96] <= 0)
    m.Equation(x[100] - 0.5*x[96] + x[101] == 0)
    m.Equation(x[102] - 0.5*x[96] + x[103] == 0)
    m.Equation(x[101] - x[104] == 0)
    m.Equation(x[102] - x[105] == 0)
    m.Equation(x[97] <= 1800)
    m.Equation(x[98] <= 2400)
    m.Equation(x[99] <= 1200)
    m.Equation(1.5*x[107] - 0.48*x[93] - 0.48*x[94] - 0.48*x[95] - 9.32*x[96] - 0.4*x[101] - 0.4*x[102] - 1.7*x[104]
        - 1.7*x[105] + x[110] == 0)
    m.Equation(x[107] <= 2566.67)
    m.Equation(x[106] + x[107] + x[108] + x[109] + x[112] == 6900)
    m.Equation(x[112] <= 1600)
    m.Equation(x[108] + x[109] >= 800)
    m.Equation(x[104] - x[113] - x[114] == 0)
    m.Equation(x[105] - x[115] == 0)
    m.Equation(x[94] + 0.7*x[96] - x[116] == 0)
    m.Equation(x[97] - 0.49*x[93] - 0.49*x[94] - 0.49*x[95] - 0.56*x[96] - 0.245*x[104] - 0.245*x[105] + 0.2*x[106]
        - x[117] == 0)
    m.Equation(x[98] - x[96] + 1.2*x[108] - x[118] == 0)
    m.Equation(x[99] - 0.5*x[101] - 0.5*x[102] - 1.4*x[104] - 1.4*x[105] + x[109] + x[111] - x[119] == 0)
    m.Equation(x[96] - x[116] <= 0)
    m.Equation(x[120] - 0.5*x[116] + x[121] == 0)
    m.Equation(x[122] - 0.5*x[116] + x[123] == 0)
    m.Equation(x[121] - x[124] == 0)
    m.Equation(x[122] - x[125] == 0)
    m.Equation(x[117] <= 1800)
    m.Equation(x[118] <= 2400)
    m.Equation(x[119] <= 1200)
    m.Equation(1.5*x[127] - 0.48*x[113] - 0.48*x[114] - 0.48*x[115] - 9.32*x[116] - 0.4*x[121] - 0.4*x[122]
        - 1.7*x[124] - 1.7*x[125] + x[130] == 0)
    m.Equation(x[127] <= 2566.67)
    m.Equation(x[126] + x[127] + x[128] + x[129] + x[132] == 6900)
    m.Equation(x[132] <= 1600)
    m.Equation(x[128] + x[129] >= 800)
    m.Equation(x[124] - x[133] - x[134] == 0)
    m.Equation(x[125] - x[135] == 0)
    m.Equation(x[114] + 0.7*x[116] - x[136] == 0)
    m.Equation(x[117] - 0.49*x[113] - 0.49*x[114] - 0.49*x[115] - 0.56*x[116] - 0.245*x[124] - 0.245*x[125]
        + 0.2*x[126] - x[137] == 0)
    m.Equation(x[118] - x[116] + 1.2*x[128] - x[138] == 0)
    m.Equation(x[119] - 0.5*x[121] - 0.5*x[122] - 1.4*x[124] - 1.4*x[125] + x[129] + x[131] - x[139] == 0)
    m.Equation(x[116] - x[136] <= 0)
    t0 = m.Intermediate(54.9*x[1] - 35*x[0] + 54.9*x[2] - 35*x[3] + 23.5*x[4] + 23.5*x[5] + 8.72*x[6] + 9.72*x[7] + 6.74*x[8]
        + 6.84*x[9] + 15*x[10] + 22.5*x[11] - 500*x[13] + 18.7*x[14] - 258.3*x[15] - 662*x[16] + 3*x[17]
        + 0.39*x[18] + 0.47*x[19] - 35*x[20] + 54.9*x[21] + 54.9*x[22] - 35*x[23] + 23.5*x[24]
        + 23.5*x[25] + 8.72*x[26] + 9.72*x[27] + 6.74*x[28] + 6.84*x[29] + 15*x[30] + 22.5*x[31]
        - 500*x[33] + 18.7*x[34] - 258.3*x[35] - 662*x[36] + 3*x[37] + 0.39*x[38] + 0.47*x[39] - 35*x[40]
        + 54.9*x[41] + 54.9*x[42] - 35*x[43] + 23.5*x[44] + 23.5*x[45] + 8.72*x[46] + 9.72*x[47]
        + 6.74*x[48] + 6.84*x[49] + 15*x[50] + 22.5*x[51] - 500*x[53] + 18.7*x[54] - 258.3*x[55]
        - 662*x[56] + 3*x[57] + 0.39*x[58] + 0.47*x[59] - 35*x[60] + 54.9*x[61] + 54.9*x[62] - 35*x[63]
        + 23.5*x[64] + 23.5*x[65] + 8.72*x[66] + 9.72*x[67] + 6.74*x[68] + 6.84*x[69] + 15*x[70]
        + 22.5*x[71] - 500*x[73] + 18.7*x[74] - 258.3*x[75] - 662*x[76] + 3*x[77] + 0.39*x[78]
        + 0.47*x[79] - 35*x[80] + 54.9*x[81] + 54.9*x[82] - 35*x[83])
    t1 = m.Intermediate(23.5*x[84] + 23.5*x[85] + 8.72*x[86] + 9.72*x[87] + 6.74*x[88] + 6.84*x[89] + 15*x[90] + 22.5*x[91]
        - 500*x[93] + 18.7*x[94] - 258.3*x[95] - 662*x[96] + 3*x[97] + 0.39*x[98] + 0.47*x[99] - 35*x[100]
        + 54.9*x[101] + 54.9*x[102] - 35*x[103] + 23.5*x[104] + 23.5*x[105] + 8.72*x[106] + 9.72*x[107]
        + 6.74*x[108] + 6.84*x[109] + 15*x[110] + 22.5*x[111] - 500*x[113] + 18.7*x[114] - 258.3*x[115]
        - 662*x[116] + 3*x[117] + 0.39*x[118] + 0.47*x[119] - 35*x[120] + 54.9*x[121] + 54.9*x[122]
        - 35*x[123] + 23.5*x[124] + 23.5*x[125] + 8.72*x[126] + 9.72*x[127] + 6.74*x[128] + 6.84*x[129]
        + 15*x[130] + 22.5*x[131] - 500*x[133] + 18.7*x[134] - 258.3*x[135] - 662*x[136] + 3*x[137]
        + 0.39*x[138] + 0.47*x[139] + 5*x[0]**2 + x[0]*x[1] + 15*x[1]**2 + x[1]*x[2] + 2*x[1]*x[4]
        + x[1]*x[5] + x[1]*x[7] + x[1]*x[10] + 15*x[2]**2 + x[2]*x[3] + x[2]*x[4] + 2*x[2]*x[5]
        + x[2]*x[7] + x[2]*x[10] + 5*x[3]**2 + 10*x[4]**2 + x[4]*x[5] + x[4]*x[7] + x[4]*x[10]
        + 10*x[5]**2 + x[5]*x[7] + x[5]*x[10] + 10*x[7]**2 + x[7]*x[10] + 5*x[10]**2)
    m.Minimize(t0 + t1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
