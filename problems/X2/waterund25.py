"""waterund25

Set:          X2, MINLPLib
Application:  Water Network Design
Type:         NLP, minimize
Solver size:  164 variables (0 integer), 87 equations, 43 slacks
Model:        121 variables, 87 constraints (44 equalities), 334 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    410.6353929, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       waterund25.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=100000) for _ in range(121)]
    m.Equation(x[0]*x[40] - 4*x[70] - 7*x[77] - 7*x[84] - 6*x[91] - 809*x[107] - 1052*x[114] - x[5]*x[55]
        - x[12]*x[58] - x[19]*x[61] - x[26]*x[64] - x[33]*x[67] == 0)
    m.Equation(x[0]*x[41] - 5*x[70] - 8*x[77] - 3*x[84] - 4*x[91] - 899*x[107] - 229*x[114] - x[5]*x[56] - x[12]*x[59]
        - x[19]*x[62] - x[26]*x[65] - x[33]*x[68] == 0)
    m.Equation(x[0]*x[42] - 9*x[70] - x[77] - x[84] - 9*x[91] - 985*x[107] - 783*x[114] - x[5]*x[57] - x[12]*x[60]
        - x[19]*x[63] - x[26]*x[66] - x[33]*x[69] == 0)
    m.Equation(x[1]*x[43] - 4*x[71] - 7*x[78] - 7*x[85] - 6*x[92] - 809*x[108] - 1052*x[115] - x[6]*x[55]
        - x[13]*x[58] - x[20]*x[61] - x[27]*x[64] - x[34]*x[67] == 0)
    m.Equation(x[1]*x[44] - 5*x[71] - 8*x[78] - 3*x[85] - 4*x[92] - 899*x[108] - 229*x[115] - x[6]*x[56] - x[13]*x[59]
        - x[20]*x[62] - x[27]*x[65] - x[34]*x[68] == 0)
    m.Equation(x[1]*x[45] - 9*x[71] - x[78] - x[85] - 9*x[92] - 985*x[108] - 783*x[115] - x[6]*x[57] - x[13]*x[60]
        - x[20]*x[63] - x[27]*x[66] - x[34]*x[69] == 0)
    m.Equation(x[2]*x[46] - 4*x[72] - 7*x[79] - 7*x[86] - 6*x[93] - 809*x[109] - 1052*x[116] - x[7]*x[55]
        - x[14]*x[58] - x[21]*x[61] - x[28]*x[64] - x[35]*x[67] == 0)
    m.Equation(x[2]*x[47] - 5*x[72] - 8*x[79] - 3*x[86] - 4*x[93] - 899*x[109] - 229*x[116] - x[7]*x[56] - x[14]*x[59]
        - x[21]*x[62] - x[28]*x[65] - x[35]*x[68] == 0)
    m.Equation(x[2]*x[48] - 9*x[72] - x[79] - x[86] - 9*x[93] - 985*x[109] - 783*x[116] - x[7]*x[57] - x[14]*x[60]
        - x[21]*x[63] - x[28]*x[66] - x[35]*x[69] == 0)
    m.Equation(x[3]*x[49] - 4*x[73] - 7*x[80] - 7*x[87] - 6*x[94] - 809*x[110] - 1052*x[117] - x[8]*x[55]
        - x[15]*x[58] - x[22]*x[61] - x[29]*x[64] - x[36]*x[67] == 0)
    m.Equation(x[3]*x[50] - 5*x[73] - 8*x[80] - 3*x[87] - 4*x[94] - 899*x[110] - 229*x[117] - x[8]*x[56] - x[15]*x[59]
        - x[22]*x[62] - x[29]*x[65] - x[36]*x[68] == 0)
    m.Equation(x[3]*x[51] - 9*x[73] - x[80] - x[87] - 9*x[94] - 985*x[110] - 783*x[117] - x[8]*x[57] - x[15]*x[60]
        - x[22]*x[63] - x[29]*x[66] - x[36]*x[69] == 0)
    m.Equation(x[4]*x[52] - 4*x[74] - 7*x[81] - 7*x[88] - 6*x[95] - 809*x[111] - 1052*x[118] - x[9]*x[55]
        - x[16]*x[58] - x[23]*x[61] - x[30]*x[64] - x[37]*x[67] == 0)
    m.Equation(x[4]*x[53] - 5*x[74] - 8*x[81] - 3*x[88] - 4*x[95] - 899*x[111] - 229*x[118] - x[9]*x[56] - x[16]*x[59]
        - x[23]*x[62] - x[30]*x[65] - x[37]*x[68] == 0)
    m.Equation(x[4]*x[54] - 9*x[74] - x[81] - x[88] - 9*x[95] - 985*x[111] - 783*x[118] - x[9]*x[57] - x[16]*x[60]
        - x[23]*x[63] - x[30]*x[66] - x[37]*x[69] == 0)
    m.Equation(-(x[0]*(x[55] - x[40])) == -702)
    m.Equation(-(x[0]*(x[56] - x[41])) == -3294)
    m.Equation(-(x[0]*(x[57] - x[42])) == -918)
    m.Equation(-(x[1]*(x[58] - x[43])) == -102138)
    m.Equation(-(x[1]*(x[59] - x[44])) == -32364)
    m.Equation(-(x[1]*(x[60] - x[45])) == -2088)
    m.Equation(-(x[2]*(x[61] - x[46])) == -118198)
    m.Equation(-(x[2]*(x[62] - x[47])) == -36838)
    m.Equation(-(x[2]*(x[63] - x[48])) == -113678)
    m.Equation(-(x[3]*(x[64] - x[49])) == -8568)
    m.Equation(-(x[3]*(x[65] - x[50])) == -44948)
    m.Equation(-(x[3]*(x[66] - x[51])) == -19788)
    m.Equation(-(x[4]*(x[67] - x[52])) == -82600)
    m.Equation(-(x[4]*(x[68] - x[53])) == -4100)
    m.Equation(-(x[4]*(x[69] - x[54])) == -90400)
    m.Equation(-(4*x[75]) - 7*x[82] - 7*x[89] - 6*x[96] - 809*x[112] - 1052*x[119] - x[10]*x[55] - x[17]*x[58]
        - x[24]*x[61] - x[31]*x[64] - x[38]*x[67] >= -22990)
    m.Equation(-(5*x[75]) - 8*x[82] - 3*x[89] - 4*x[96] - 899*x[112] - 229*x[119] - x[10]*x[56] - x[17]*x[59]
        - x[24]*x[62] - x[31]*x[65] - x[38]*x[68] >= -61940)
    m.Equation(-(9*x[75]) - x[82] - x[89] - 9*x[96] - 985*x[112] - 783*x[119] - x[10]*x[57] - x[17]*x[60]
        - x[24]*x[63] - x[31]*x[66] - x[38]*x[69] >= -8740)
    m.Equation(-(4*x[76]) - 7*x[83] - 7*x[90] - 6*x[97] - 809*x[113] - 1052*x[120] - x[11]*x[55] - x[18]*x[58]
        - x[25]*x[61] - x[32]*x[64] - x[39]*x[67] >= -30900)
    m.Equation(-(5*x[76]) - 8*x[83] - 3*x[90] - 4*x[97] - 899*x[113] - 229*x[120] - x[11]*x[56] - x[18]*x[59]
        - x[25]*x[62] - x[32]*x[65] - x[39]*x[68] >= -6700)
    m.Equation(-(9*x[76]) - x[83] - x[90] - 9*x[97] - 985*x[113] - 783*x[120] - x[11]*x[57] - x[18]*x[60]
        - x[25]*x[63] - x[32]*x[66] - x[39]*x[69] >= -37200)
    m.Equation(x[0] - x[5] - x[12] - x[19] - x[26] - x[33] - x[70] - x[77] - x[84] - x[91] - x[107] - x[114] == 0)
    m.Equation(x[1] - x[6] - x[13] - x[20] - x[27] - x[34] - x[71] - x[78] - x[85] - x[92] - x[108] - x[115] == 0)
    m.Equation(x[2] - x[7] - x[14] - x[21] - x[28] - x[35] - x[72] - x[79] - x[86] - x[93] - x[109] - x[116] == 0)
    m.Equation(x[3] - x[8] - x[15] - x[22] - x[29] - x[36] - x[73] - x[80] - x[87] - x[94] - x[110] - x[117] == 0)
    m.Equation(x[4] - x[9] - x[16] - x[23] - x[30] - x[37] - x[74] - x[81] - x[88] - x[95] - x[111] - x[118] == 0)
    m.Equation(-x[10] - x[17] - x[24] - x[31] - x[38] - x[75] - x[82] - x[89] - x[96] - x[112] - x[119] == -95)
    m.Equation(-x[11] - x[18] - x[25] - x[32] - x[39] - x[76] - x[83] - x[90] - x[97] - x[113] - x[120] == -50)
    m.Equation(x[0] - x[5] - x[6] - x[7] - x[8] - x[9] - x[10] - x[11] - x[100] == 0)
    m.Equation(x[1] - x[12] - x[13] - x[14] - x[15] - x[16] - x[17] - x[18] - x[101] == 0)
    m.Equation(x[2] - x[19] - x[20] - x[21] - x[22] - x[23] - x[24] - x[25] - x[102] == 0)
    m.Equation(x[3] - x[26] - x[27] - x[28] - x[29] - x[30] - x[31] - x[32] - x[103] == 0)
    m.Equation(x[4] - x[33] - x[34] - x[35] - x[36] - x[37] - x[38] - x[39] - x[104] == 0)
    m.Equation(-x[105] - x[107] - x[108] - x[109] - x[110] - x[111] - x[112] - x[113] == -55)
    m.Equation(-x[106] - x[114] - x[115] - x[116] - x[117] - x[118] - x[119] - x[120] == -80)
    m.Equation(x[40] <= 857)
    m.Equation(x[41] <= 479)
    m.Equation(x[42] <= 781)
    m.Equation(x[43] <= 71)
    m.Equation(x[44] <= 990)
    m.Equation(x[45] <= 998)
    m.Equation(x[46] <= 650)
    m.Equation(x[47] <= 759)
    m.Equation(x[48] <= 54)
    m.Equation(x[49] <= 905)
    m.Equation(x[50] <= 120)
    m.Equation(x[51] <= 452)
    m.Equation(x[52] <= 366)
    m.Equation(x[53] <= 169)
    m.Equation(x[54] <= 169)
    m.Equation(x[55] <= 870)
    m.Equation(x[56] <= 540)
    m.Equation(x[57] <= 798)
    m.Equation(x[58] <= 658)
    m.Equation(x[59] <= 1176)
    m.Equation(x[60] <= 1010)
    m.Equation(x[61] <= 1173)
    m.Equation(x[62] <= 922)
    m.Equation(x[63] <= 557)
    m.Equation(x[64] <= 1031)
    m.Equation(x[65] <= 781)
    m.Equation(x[66] <= 743)
    m.Equation(x[67] <= 1192)
    m.Equation(x[68] <= 210)
    m.Equation(x[69] <= 1073)
    m.Equation(x[0] <= 54)
    m.Equation(x[1] <= 174)
    m.Equation(x[2] <= 226)
    m.Equation(x[3] <= 68)
    m.Equation(x[4] <= 100)
    m.Equation(x[98] <= 0)
    m.Equation(x[99] <= 0)
    m.Minimize(x[70] + x[71] + x[72] + x[73] + x[74] + x[75] + x[76] + x[77] + x[78] + x[79] + x[80] + x[81] + x[82]
        + x[83] + x[84] + x[85] + x[86] + x[87] + x[88] + x[89] + x[90] + x[91] + x[92] + x[93] + x[94]
        + x[95] + x[96] + x[97])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
