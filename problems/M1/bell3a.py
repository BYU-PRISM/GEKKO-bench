"""bell3a

Set:          M1, MIPLIB 3
Application:  fiber optic network design
Type:         MILP, minimize
Solver size:  256 variables (71 integer), 123 equations, 123 slacks
Model:        133 variables, 123 constraints (0 equalities), 441 linear or quadratic nonzeros
Features:     mixed binary and integer; inequality constraints only; wide coefficient range (2e+07)
Reference:    878430.32, optimal (MIPLIB 3 catalogue)
Checked:      model equals the source; same answer
Source:       bell3a.gz
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(39)]
    x += [m.Var(0, lb=0, ub=1000, integer=integer) for _ in range(32)]
    x += [m.Var(0, lb=0) for _ in range(62)]
    m.Equation(x[1] - x[0] <= 0)
    m.Equation(x[2] - x[1] <= 0)
    m.Equation(x[3] - x[2] <= 0)
    m.Equation(x[4] - x[3] <= 0)
    m.Equation(x[5] - x[4] <= 0)
    m.Equation(x[6] - x[5] <= 0)
    m.Equation(x[7] - x[6] <= 0)
    m.Equation(x[8] - x[7] <= 0)
    m.Equation(x[9] - x[4] <= 0)
    m.Equation(x[10] - x[9] <= 0)
    m.Equation(x[11] - x[10] <= 0)
    m.Equation(x[12] - x[11] <= 0)
    m.Equation(x[13] - x[9] <= 0)
    m.Equation(x[14] - x[4] <= 0)
    m.Equation(x[15] - x[14] <= 0)
    m.Equation(x[16] - x[15] <= 0)
    m.Equation(x[17] - x[16] <= 0)
    m.Equation(x[18] - x[5] <= 0)
    m.Equation(x[19] - x[18] <= 0)
    m.Equation(x[20] - x[6] <= 0)
    m.Equation(x[21] - x[5] <= 0)
    m.Equation(x[22] - x[5] <= 0)
    m.Equation(x[23] - 20*x[0] + x[39] <= 0)
    m.Equation(x[24] - 20*x[1] + x[40] <= 0)
    m.Equation(x[25] - 20*x[2] + x[41] <= 0)
    m.Equation(x[26] - 20*x[3] + x[42] <= 0)
    m.Equation(x[27] - 20*x[4] + x[43] <= 0)
    m.Equation(x[28] - 20*x[5] + x[44] <= 0)
    m.Equation(x[29] - 20*x[6] + x[45] <= 0)
    m.Equation(x[30] - 20*x[8] + x[46] <= 0)
    m.Equation(x[31] - 20*x[9] + x[47] <= 0)
    m.Equation(x[32] - 20*x[11] + x[48] <= 0)
    m.Equation(x[33] - 20*x[12] + x[49] <= 0)
    m.Equation(x[34] - 20*x[14] + x[50] <= 0)
    m.Equation(x[35] - 20*x[15] + x[51] <= 0)
    m.Equation(x[36] - 20*x[16] + x[52] <= 0)
    m.Equation(x[37] - 20*x[19] + x[53] <= 0)
    m.Equation(x[38] - 20*x[20] + x[54] <= 0)
    m.Equation(x[95] - 672*x[23] - 1344*x[39] - x[94] + x[117] <= 0)
    m.Equation(x[96] - 672*x[24] - 1344*x[40] - x[95] + x[118] <= 0)
    m.Equation(x[97] - 672*x[25] - 1344*x[41] - x[96] + x[119] <= 0)
    m.Equation(x[98] - 672*x[26] - 1344*x[42] - x[97] + x[120] <= 0)
    m.Equation(x[99] - 672*x[27] - 1344*x[43] - x[98] + x[103] + x[108] + x[121] <= 0)
    m.Equation(x[100] - 672*x[28] - 1344*x[44] - x[99] + x[112] + x[115] + x[116] + x[122] <= 0)
    m.Equation(x[101] - 672*x[29] - 1344*x[45] - x[100] + x[114] + x[123] <= 0)
    m.Equation(x[102] - x[101] <= 0)
    m.Equation(x[124] - 672*x[30] - 1344*x[46] - x[102] <= 0)
    m.Equation(x[104] - 672*x[31] - 1344*x[47] - x[103] + x[107] + x[125] <= 0)
    m.Equation(x[105] - x[104] <= 0)
    m.Equation(x[106] - 672*x[32] - 1344*x[48] - x[105] + x[126] <= 0)
    m.Equation(x[127] - 672*x[33] - 1344*x[49] - x[106] <= 0)
    m.Equation(-x[107] <= 0)
    m.Equation(x[109] - 672*x[34] - 1344*x[50] - x[108] + x[128] <= 0)
    m.Equation(x[110] - 672*x[35] - 1344*x[51] - x[109] + x[129] <= 0)
    m.Equation(x[111] - 672*x[36] - 1344*x[52] - x[110] + x[130] <= 0)
    m.Equation(-x[111] <= 0)
    m.Equation(x[113] - x[112] <= 0)
    m.Equation(x[131] - 672*x[37] - 1344*x[53] - x[113] <= 0)
    m.Equation(x[132] - 672*x[38] - 1344*x[54] - x[114] <= 0)
    m.Equation(-x[115] <= 0)
    m.Equation(-x[116] <= 0)
    m.Equation(x[117] - 24*x[55] <= 0)
    m.Equation(x[118] - 24*x[56] <= 0)
    m.Equation(x[119] - 24*x[57] <= 0)
    m.Equation(x[120] - 24*x[58] <= 0)
    m.Equation(x[121] - 24*x[59] <= 0)
    m.Equation(x[122] - 24*x[60] <= 0)
    m.Equation(x[123] - 24*x[61] <= 0)
    m.Equation(x[124] - 24*x[62] <= 0)
    m.Equation(x[125] - 24*x[63] <= 0)
    m.Equation(x[126] - 24*x[64] <= 0)
    m.Equation(x[127] - 24*x[65] <= 0)
    m.Equation(x[128] - 24*x[66] <= 0)
    m.Equation(x[129] - 24*x[67] <= 0)
    m.Equation(x[130] - 24*x[68] <= 0)
    m.Equation(x[131] - 24*x[69] <= 0)
    m.Equation(x[132] - 24*x[70] <= 0)
    m.Equation(x[72] - x[71] - x[117] <= -100)
    m.Equation(x[73] - x[72] - x[118] <= -50)
    m.Equation(x[74] - x[73] - x[119] <= -200)
    m.Equation(x[75] - x[74] - x[120] <= -10)
    m.Equation(x[76] - x[75] + x[80] + x[85] - x[121] <= 0)
    m.Equation(x[77] - x[76] + x[89] + x[92] + x[93] - x[122] <= 0)
    m.Equation(x[78] - x[77] + x[91] - x[123] <= -150)
    m.Equation(x[79] - x[78] <= -10)
    m.Equation(-x[79] - x[124] <= -500)
    m.Equation(x[81] - x[80] + x[84] - x[125] <= 0)
    m.Equation(x[82] - x[81] <= -50)
    m.Equation(x[83] - x[82] - x[126] <= -160)
    m.Equation(-x[83] - x[127] <= -100)
    m.Equation(-x[84] <= -300)
    m.Equation(x[86] - x[85] - x[128] <= -100)
    m.Equation(x[87] - x[86] - x[129] <= -150)
    m.Equation(x[88] - x[87] - x[130] <= -10)
    m.Equation(-x[88] <= -20)
    m.Equation(x[90] - x[89] <= 0)
    m.Equation(-x[90] - x[131] <= -600)
    m.Equation(-x[91] - x[132] <= -200)
    m.Equation(-x[92] <= -100)
    m.Equation(-x[93] <= -50)
    m.Equation(x[0] + 0.000833*x[71] + 8.3e-05*x[94] <= 2)
    m.Equation(x[1] + 0.000833*x[72] + 8.3e-05*x[95] <= 1)
    m.Equation(x[2] + 0.000833*x[73] + 8.3e-05*x[96] <= 2)
    m.Equation(x[3] + 0.000833*x[74] + 8.3e-05*x[97] <= 1)
    m.Equation(x[4] + 0.000833*x[75] + 8.3e-05*x[98] <= 1)
    m.Equation(x[5] + 0.000833*x[76] + 8.3e-05*x[99] <= 13)
    m.Equation(x[6] + 0.000833*x[77] + 8.3e-05*x[100] <= 2)
    m.Equation(x[7] + 0.000833*x[78] + 8.3e-05*x[101] <= 1)
    m.Equation(x[8] + 0.000833*x[79] + 8.3e-05*x[102] <= 2)
    m.Equation(x[9] + 0.000833*x[80] + 8.3e-05*x[103] <= 13)
    m.Equation(x[10] + 0.000833*x[81] + 8.3e-05*x[104] <= 1)
    m.Equation(x[11] + 0.000833*x[82] + 8.3e-05*x[105] <= 3)
    m.Equation(x[12] + 0.000833*x[83] + 8.3e-05*x[106] <= 2)
    m.Equation(x[13] + 0.000833*x[84] + 8.3e-05*x[107] <= 2)
    m.Equation(x[14] + 0.000833*x[85] + 8.3e-05*x[108] <= 2)
    m.Equation(x[15] + 0.000833*x[86] + 8.3e-05*x[109] <= 2)
    m.Equation(x[16] + 0.000833*x[87] + 8.3e-05*x[110] <= 2)
    m.Equation(x[17] + 0.000833*x[88] + 8.3e-05*x[111] <= 2)
    m.Equation(x[18] + 0.000833*x[89] + 8.3e-05*x[112] <= 1)
    m.Equation(x[19] + 0.000833*x[90] + 8.3e-05*x[113] <= 1)
    m.Equation(x[20] + 0.000833*x[91] + 8.3e-05*x[114] <= 2)
    m.Equation(x[21] + 0.000833*x[92] + 8.3e-05*x[115] <= 13)
    m.Equation(x[22] + 0.000833*x[93] + 8.3e-05*x[116] <= 99)
    t0 = m.Intermediate(43000*x[23] + 43000*x[24] + 43000*x[25] + 43000*x[26] + 43000*x[27] + 43000*x[28] + 43000*x[29]
        + 43000*x[30] + 43000*x[31] + 43000*x[32] + 43000*x[33] + 43000*x[34] + 43000*x[35] + 44000*x[36]
        + 43000*x[37] + 43000*x[38] + 58000*x[39] + 58000*x[40] + 58000*x[41] + 58000*x[42] + 58000*x[43]
        + 58000*x[44] + 59000*x[45] + 60000*x[46] + 59000*x[47] + 59000*x[48] + 59000*x[49] + 59000*x[50]
        + 59000*x[51] + 60000*x[52] + 59000*x[53] + 59000*x[54] + 10000*x[55] + 10000*x[56] + 10000*x[57]
        + 10000*x[58] + 10000*x[59] + 10000*x[60] + 10000*x[61] + 10000*x[62] + 10000*x[63] + 10000*x[64]
        + 10000*x[65] + 10000*x[66] + 10000*x[67] + 10000*x[68] + 10000*x[69] + 10000*x[70] + 12.775*x[71]
        + 16.425*x[72] + 18.25*x[73] + 21.17*x[74] + 18.98*x[75] + 14.6*x[76] + 36.5*x[77] + 73*x[78]
        + 73*x[79] + 18.25*x[80] + 10.95*x[81] + 21.9*x[82] + 51.1*x[83] + 10.585*x[84] + 80.8475*x[85]
        + 88.5125*x[86] + 95.63*x[87] + 25.55*x[88] + 14.6*x[89] + 58.4*x[90] + 73*x[91] + 21.9*x[92]
        + 0.073*x[93] + 1.2775*x[94] + 1.6425*x[95] + 1.825*x[96] + 2.117*x[97] + 1.898*x[98] + 1.46*x[99]
        + 3.65*x[100] + 7.3*x[101] + 7.3*x[102])
    t1 = m.Intermediate(1.825*x[103] + 1.095*x[104] + 2.19*x[105] + 5.11*x[106] + 1.0585*x[107] + 8.08475*x[108]
        + 8.85125*x[109] + 9.563*x[110] + 2.555*x[111] + 1.46*x[112] + 5.84*x[113] + 7.3*x[114]
        + 2.19*x[115] + 0.0073*x[116])
    m.Minimize(t0 + t1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
