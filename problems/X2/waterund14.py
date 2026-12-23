"""waterund14

Set:          X2, MINLPLib
Application:  Water Network Design
Type:         NLP, minimize
Solver size:  198 variables (0 integer), 135 equations, 73 slacks
Model:        125 variables, 135 constraints (62 equalities), 371 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    329.5698382, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       waterund14.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=100000) for _ in range(125)]
    m.Equation(x[0]*x[32] - 15*x[87] - 300*x[104] - 400*x[111] - 90*x[118] - x[4]*x[56] - x[11]*x[62] - x[18]*x[68]
        - x[25]*x[74] == 0)
    m.Equation(x[0]*x[33] - 25*x[80] - 140*x[104] - 155*x[111] - 100*x[118] - x[4]*x[57] - x[11]*x[63] - x[18]*x[69]
        - x[25]*x[75] == 0)
    m.Equation(x[0]*x[34] - 2*x[80] - 200*x[104] - 180*x[111] - 300*x[118] - x[4]*x[58] - x[11]*x[64] - x[18]*x[70]
        - x[25]*x[76] == 0)
    m.Equation(x[0]*x[35] - 4*x[80] - 9*x[87] - 170*x[104] - 220*x[111] - 220*x[118] - x[4]*x[59] - x[11]*x[65]
        - x[18]*x[71] - x[25]*x[77] == 0)
    m.Equation(x[0]*x[36] - 3*x[87] - 130*x[104] - 110*x[111] - 80*x[118] - x[4]*x[60] - x[11]*x[66] - x[18]*x[72]
        - x[25]*x[78] == 0)
    m.Equation(x[0]*x[37] - 2*x[80] - 200*x[104] - 190*x[111] - 115*x[118] - x[4]*x[61] - x[11]*x[67] - x[18]*x[73]
        - x[25]*x[79] == 0)
    m.Equation(x[1]*x[38] - 15*x[88] - 300*x[105] - 400*x[112] - 90*x[119] - x[5]*x[56] - x[12]*x[62] - x[19]*x[68]
        - x[26]*x[74] == 0)
    m.Equation(x[1]*x[39] - 25*x[81] - 140*x[105] - 155*x[112] - 100*x[119] - x[5]*x[57] - x[12]*x[63] - x[19]*x[69]
        - x[26]*x[75] == 0)
    m.Equation(x[1]*x[40] - 2*x[81] - 200*x[105] - 180*x[112] - 300*x[119] - x[5]*x[58] - x[12]*x[64] - x[19]*x[70]
        - x[26]*x[76] == 0)
    m.Equation(x[1]*x[41] - 4*x[81] - 9*x[88] - 170*x[105] - 220*x[112] - 220*x[119] - x[5]*x[59] - x[12]*x[65]
        - x[19]*x[71] - x[26]*x[77] == 0)
    m.Equation(x[1]*x[42] - 3*x[88] - 130*x[105] - 110*x[112] - 80*x[119] - x[5]*x[60] - x[12]*x[66] - x[19]*x[72]
        - x[26]*x[78] == 0)
    m.Equation(x[1]*x[43] - 2*x[81] - 200*x[105] - 190*x[112] - 115*x[119] - x[5]*x[61] - x[12]*x[67] - x[19]*x[73]
        - x[26]*x[79] == 0)
    m.Equation(x[2]*x[44] - 15*x[89] - 300*x[106] - 400*x[113] - 90*x[120] - x[6]*x[56] - x[13]*x[62] - x[20]*x[68]
        - x[27]*x[74] == 0)
    m.Equation(x[2]*x[45] - 25*x[82] - 140*x[106] - 155*x[113] - 100*x[120] - x[6]*x[57] - x[13]*x[63] - x[20]*x[69]
        - x[27]*x[75] == 0)
    m.Equation(x[2]*x[46] - 2*x[82] - 200*x[106] - 180*x[113] - 300*x[120] - x[6]*x[58] - x[13]*x[64] - x[20]*x[70]
        - x[27]*x[76] == 0)
    m.Equation(x[2]*x[47] - 4*x[82] - 9*x[89] - 170*x[106] - 220*x[113] - 220*x[120] - x[6]*x[59] - x[13]*x[65]
        - x[20]*x[71] - x[27]*x[77] == 0)
    m.Equation(x[2]*x[48] - 3*x[89] - 130*x[106] - 110*x[113] - 80*x[120] - x[6]*x[60] - x[13]*x[66] - x[20]*x[72]
        - x[27]*x[78] == 0)
    m.Equation(x[2]*x[49] - 2*x[82] - 200*x[106] - 190*x[113] - 115*x[120] - x[6]*x[61] - x[13]*x[67] - x[20]*x[73]
        - x[27]*x[79] == 0)
    m.Equation(x[3]*x[50] - 15*x[90] - 300*x[107] - 400*x[114] - 90*x[121] - x[7]*x[56] - x[14]*x[62] - x[21]*x[68]
        - x[28]*x[74] == 0)
    m.Equation(x[3]*x[51] - 25*x[83] - 140*x[107] - 155*x[114] - 100*x[121] - x[7]*x[57] - x[14]*x[63] - x[21]*x[69]
        - x[28]*x[75] == 0)
    m.Equation(x[3]*x[52] - 2*x[83] - 200*x[107] - 180*x[114] - 300*x[121] - x[7]*x[58] - x[14]*x[64] - x[21]*x[70]
        - x[28]*x[76] == 0)
    m.Equation(x[3]*x[53] - 4*x[83] - 9*x[90] - 170*x[107] - 220*x[114] - 220*x[121] - x[7]*x[59] - x[14]*x[65]
        - x[21]*x[71] - x[28]*x[77] == 0)
    m.Equation(x[3]*x[54] - 3*x[90] - 130*x[107] - 110*x[114] - 80*x[121] - x[7]*x[60] - x[14]*x[66] - x[21]*x[72]
        - x[28]*x[78] == 0)
    m.Equation(x[3]*x[55] - 2*x[83] - 200*x[107] - 190*x[114] - 115*x[121] - x[7]*x[61] - x[14]*x[67] - x[21]*x[73]
        - x[28]*x[79] == 0)
    m.Equation(-(x[0]*(x[56] - x[32])) == -10560)
    m.Equation(-(x[0]*(x[57] - x[33])) == -4320)
    m.Equation(-(x[0]*(x[58] - x[34])) == -4560)
    m.Equation(-(x[0]*(x[59] - x[35])) == -12000)
    m.Equation(-(x[0]*(x[60] - x[36])) == -3960)
    m.Equation(-(x[0]*(x[61] - x[37])) == -6000)
    m.Equation(-(x[1]*(x[62] - x[38])) == -2400)
    m.Equation(-(x[1]*(x[63] - x[39])) == -3400)
    m.Equation(-(x[1]*(x[64] - x[40])) == -1150)
    m.Equation(-(x[1]*(x[65] - x[41])) == -5000)
    m.Equation(-(x[1]*(x[66] - x[42])) == -2000)
    m.Equation(-(x[1]*(x[67] - x[43])) == -5000)
    m.Equation(-(x[2]*(x[68] - x[44])) == -7200)
    m.Equation(-(x[2]*(x[69] - x[45])) == -2400)
    m.Equation(-(x[2]*(x[70] - x[46])) == -2880)
    m.Equation(-(x[2]*(x[71] - x[47])) == -8000)
    m.Equation(-(x[2]*(x[72] - x[48])) == -4000)
    m.Equation(-(x[2]*(x[73] - x[49])) == -2400)
    m.Equation(-(x[3]*(x[74] - x[50])) == -9000)
    m.Equation(-(x[3]*(x[75] - x[51])) == -14130)
    m.Equation(-(x[3]*(x[76] - x[52])) == -11700)
    m.Equation(-(x[3]*(x[77] - x[53])) == -9000)
    m.Equation(-(x[3]*(x[78] - x[54])) == -5400)
    m.Equation(-(x[3]*(x[79] - x[55])) == -18000)
    m.Equation(-(15*x[91]) - 300*x[108] - 400*x[115] - 90*x[122] - x[8]*x[56] - x[15]*x[62] - x[22]*x[68]
        - x[29]*x[74] >= -4000)
    m.Equation(-(25*x[84]) - 140*x[108] - 155*x[115] - 100*x[122] - x[8]*x[57] - x[15]*x[63] - x[22]*x[69]
        - x[29]*x[75] >= -800)
    m.Equation(-(2*x[84]) - 200*x[108] - 180*x[115] - 300*x[122] - x[8]*x[58] - x[15]*x[64] - x[22]*x[70]
        - x[29]*x[76] >= -600)
    m.Equation(-(4*x[84]) - 9*x[91] - 170*x[108] - 220*x[115] - 220*x[122] - x[8]*x[59] - x[15]*x[65] - x[22]*x[71]
        - x[29]*x[77] >= -1600)
    m.Equation(-(3*x[91]) - 130*x[108] - 110*x[115] - 80*x[122] - x[8]*x[60] - x[15]*x[66] - x[22]*x[72] - x[29]*x[78] >= -600)
    m.Equation(-(2*x[84]) - 200*x[108] - 190*x[115] - 115*x[122] - x[8]*x[61] - x[15]*x[67] - x[22]*x[73]
        - x[29]*x[79] >= -2000)
    m.Equation(-(15*x[92]) - 300*x[109] - 400*x[116] - 90*x[123] - x[9]*x[56] - x[16]*x[62] - x[23]*x[68]
        - x[30]*x[74] >= -18000)
    m.Equation(-(25*x[85]) - 140*x[109] - 155*x[116] - 100*x[123] - x[9]*x[57] - x[16]*x[63] - x[23]*x[69]
        - x[30]*x[75] >= -3300)
    m.Equation(-(2*x[85]) - 200*x[109] - 180*x[116] - 300*x[123] - x[9]*x[58] - x[16]*x[64] - x[23]*x[70]
        - x[30]*x[76] >= -4800)
    m.Equation(-(4*x[85]) - 9*x[92] - 170*x[109] - 220*x[116] - 220*x[123] - x[9]*x[59] - x[16]*x[65] - x[23]*x[71]
        - x[30]*x[77] >= -7200)
    m.Equation(-(3*x[92]) - 130*x[109] - 110*x[116] - 80*x[123] - x[9]*x[60] - x[16]*x[66] - x[23]*x[72] - x[30]*x[78] >= -3600)
    m.Equation(-(2*x[85]) - 200*x[109] - 190*x[116] - 115*x[123] - x[9]*x[61] - x[16]*x[67] - x[23]*x[73]
        - x[30]*x[79] >= -5400)
    m.Equation(-(15*x[93]) - 300*x[110] - 400*x[117] - 90*x[124] - x[10]*x[56] - x[17]*x[62] - x[24]*x[68]
        - x[31]*x[74] >= -1400)
    m.Equation(-(25*x[86]) - 140*x[110] - 155*x[117] - 100*x[124] - x[10]*x[57] - x[17]*x[63] - x[24]*x[69]
        - x[31]*x[75] >= -1750)
    m.Equation(-(2*x[86]) - 200*x[110] - 180*x[117] - 300*x[124] - x[10]*x[58] - x[17]*x[64] - x[24]*x[70]
        - x[31]*x[76] >= -7000)
    m.Equation(-(4*x[86]) - 9*x[93] - 170*x[110] - 220*x[117] - 220*x[124] - x[10]*x[59] - x[17]*x[65] - x[24]*x[71]
        - x[31]*x[77] >= -1400)
    m.Equation(-(3*x[93]) - 130*x[110] - 110*x[117] - 80*x[124] - x[10]*x[60] - x[17]*x[66] - x[24]*x[72]
        - x[31]*x[78] >= -2800)
    m.Equation(-(2*x[86]) - 200*x[110] - 190*x[117] - 115*x[124] - x[10]*x[61] - x[17]*x[67] - x[24]*x[73]
        - x[31]*x[79] >= -3150)
    m.Equation(x[0] - x[4] - x[11] - x[18] - x[25] - x[80] - x[87] - x[104] - x[111] - x[118] == 0)
    m.Equation(x[1] - x[5] - x[12] - x[19] - x[26] - x[81] - x[88] - x[105] - x[112] - x[119] == 0)
    m.Equation(x[2] - x[6] - x[13] - x[20] - x[27] - x[82] - x[89] - x[106] - x[113] - x[120] == 0)
    m.Equation(x[3] - x[7] - x[14] - x[21] - x[28] - x[83] - x[90] - x[107] - x[114] - x[121] == 0)
    m.Equation(-x[8] - x[15] - x[22] - x[29] - x[84] - x[91] - x[108] - x[115] - x[122] == -20)
    m.Equation(-x[9] - x[16] - x[23] - x[30] - x[85] - x[92] - x[109] - x[116] - x[123] == -60)
    m.Equation(-x[10] - x[17] - x[24] - x[31] - x[86] - x[93] - x[110] - x[117] - x[124] == -70)
    m.Equation(x[0] - x[4] - x[5] - x[6] - x[7] - x[8] - x[9] - x[10] - x[97] == 0)
    m.Equation(x[1] - x[11] - x[12] - x[13] - x[14] - x[15] - x[16] - x[17] - x[98] == 0)
    m.Equation(x[2] - x[18] - x[19] - x[20] - x[21] - x[22] - x[23] - x[24] - x[99] == 0)
    m.Equation(x[3] - x[25] - x[26] - x[27] - x[28] - x[29] - x[30] - x[31] - x[100] == 0)
    m.Equation(-x[101] - x[104] - x[105] - x[106] - x[107] - x[108] - x[109] - x[110] == -30)
    m.Equation(-x[102] - x[111] - x[112] - x[113] - x[114] - x[115] - x[116] - x[117] == -70)
    m.Equation(-x[103] - x[118] - x[119] - x[120] - x[121] - x[122] - x[123] - x[124] == -40)
    m.Equation(x[32] <= 112)
    m.Equation(x[33] <= 54)
    m.Equation(x[34] <= 12)
    m.Equation(x[35] <= 134)
    m.Equation(x[36] <= 12)
    m.Equation(x[37] <= 30)
    m.Equation(x[38] <= 32)
    m.Equation(x[39] <= 12)
    m.Equation(x[40] <= 47)
    m.Equation(x[41] <= 56)
    m.Equation(x[42] <= 40)
    m.Equation(x[43] <= 100)
    m.Equation(x[44] <= 10)
    m.Equation(x[45] <= 80)
    m.Equation(x[46] <= 54)
    m.Equation(x[47] <= 39)
    m.Equation(x[48] <= 80)
    m.Equation(x[49] <= 60)
    m.Equation(x[50] <= 45)
    m.Equation(x[51] <= 93)
    m.Equation(x[52] <= 70)
    m.Equation(x[53] <= 177)
    m.Equation(x[54] <= 20)
    m.Equation(x[55] <= 20)
    m.Equation(x[56] <= 200)
    m.Equation(x[57] <= 90)
    m.Equation(x[58] <= 50)
    m.Equation(x[59] <= 234)
    m.Equation(x[60] <= 45)
    m.Equation(x[61] <= 80)
    m.Equation(x[62] <= 80)
    m.Equation(x[63] <= 80)
    m.Equation(x[64] <= 70)
    m.Equation(x[65] <= 156)
    m.Equation(x[66] <= 80)
    m.Equation(x[67] <= 200)
    m.Equation(x[68] <= 100)
    m.Equation(x[69] <= 110)
    m.Equation(x[70] <= 90)
    m.Equation(x[71] <= 139)
    m.Equation(x[72] <= 130)
    m.Equation(x[73] <= 90)
    m.Equation(x[74] <= 145)
    m.Equation(x[75] <= 250)
    m.Equation(x[76] <= 200)
    m.Equation(x[77] <= 277)
    m.Equation(x[78] <= 80)
    m.Equation(x[79] <= 220)
    m.Equation(x[0] <= 120)
    m.Equation(x[1] <= 50)
    m.Equation(x[2] <= 80)
    m.Equation(x[3] <= 90)
    m.Equation(x[94] <= 0)
    m.Equation(x[95] <= 0)
    m.Equation(x[96] <= 0)
    m.Minimize(x[80] + x[81] + x[82] + x[83] + x[84] + x[85] + x[86] + x[87] + x[88] + x[89] + x[90] + x[91] + x[92]
        + x[93])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
