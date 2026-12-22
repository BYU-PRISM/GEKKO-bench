"""bell5

Set:          M1, MIPLIB 3
Application:  fiber optic network design
Type:         MILP, minimize
Solver size:  195 variables (58 integer), 91 equations, 91 slacks
Model:        104 variables, 91 constraints (0 equalities), 340 linear or quadratic nonzeros
Features:     mixed binary and integer; inequality constraints only; wide coefficient range (2e+07)
Reference:    8966406.49, optimal (MIPLIB 3 catalogue)
Checked:      model equals the source; same answer
Source:       bell5.gz
Also in:      M5/bell5, M5/bell5-mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(30)]
    x += [m.Var(0, lb=0, ub=10000, integer=integer) for _ in range(8)]
    x += [m.Var(0, lb=0, ub=1000, integer=integer) for _ in range(14)]
    x += [m.Var(0, lb=0, ub=100, integer=integer) for _ in range(6)]
    x += [m.Var(0, lb=0) for _ in range(46)]
    m.Equation(x[1] - x[0] <= 0)
    m.Equation(x[2] - x[1] <= 0)
    m.Equation(x[3] - x[2] <= 0)
    m.Equation(x[4] - x[3] <= 0)
    m.Equation(x[5] - x[4] <= 0)
    m.Equation(x[6] - x[4] <= 0)
    m.Equation(x[7] - x[6] <= 0)
    m.Equation(x[8] - x[7] <= 0)
    m.Equation(x[9] - x[3] <= 0)
    m.Equation(x[10] - x[9] <= 0)
    m.Equation(x[11] - x[10] <= 0)
    m.Equation(x[12] - x[1] <= 0)
    m.Equation(x[13] - x[12] <= 0)
    m.Equation(x[14] - x[13] <= 0)
    m.Equation(x[15] - x[0] <= 0)
    m.Equation(x[16] - 20*x[0] + x[30] <= 0)
    m.Equation(x[17] - 20*x[1] + x[31] <= 0)
    m.Equation(x[18] - 20*x[2] + x[32] <= 0)
    m.Equation(x[19] - 20*x[3] + x[33] <= 0)
    m.Equation(x[20] - 20*x[4] + x[34] <= 0)
    m.Equation(x[21] - 20*x[5] + x[35] <= 0)
    m.Equation(x[22] - 20*x[6] + x[36] <= 0)
    m.Equation(x[23] - 20*x[8] + x[37] <= 0)
    m.Equation(x[24] - 20*x[9] + x[38] <= 0)
    m.Equation(x[25] - 20*x[10] + x[39] <= 0)
    m.Equation(x[26] - 20*x[11] + x[40] <= 0)
    m.Equation(x[27] - 20*x[12] + x[41] <= 0)
    m.Equation(x[28] - 20*x[13] + x[42] <= 0)
    m.Equation(x[29] - 20*x[15] + x[43] <= 0)
    m.Equation(x[75] - 672*x[16] - 1344*x[30] - x[74] + x[89] + x[90] <= 0)
    m.Equation(x[76] - 672*x[17] - 1344*x[31] - x[75] + x[86] + x[91] <= 0)
    m.Equation(x[77] - 672*x[18] - 1344*x[32] - x[76] + x[92] <= 0)
    m.Equation(x[78] - 672*x[19] - 1344*x[33] - x[77] + x[83] + x[93] <= 0)
    m.Equation(x[79] - 672*x[20] - 1344*x[34] - x[78] + x[80] + x[94] <= 0)
    m.Equation(x[95] - 672*x[21] - 1344*x[35] - x[79] <= 0)
    m.Equation(x[81] - 672*x[22] - 1344*x[36] - x[80] + x[96] <= 0)
    m.Equation(x[82] - x[81] <= 0)
    m.Equation(x[97] - 672*x[23] - 1344*x[37] - x[82] <= 0)
    m.Equation(x[84] - 672*x[24] - 1344*x[38] - x[83] + x[98] <= 0)
    m.Equation(x[85] - 672*x[25] - 1344*x[39] - x[84] + x[99] <= 0)
    m.Equation(x[100] - 672*x[26] - 1344*x[40] - x[85] <= 0)
    m.Equation(x[87] - 672*x[27] - 1344*x[41] - x[86] + x[101] <= 0)
    m.Equation(x[88] - 672*x[28] - 1344*x[42] - x[87] + x[102] <= 0)
    m.Equation(-x[88] <= 0)
    m.Equation(x[103] - 672*x[29] - 1344*x[43] - x[89] <= 0)
    m.Equation(x[90] - 24*x[44] <= 0)
    m.Equation(x[91] - 24*x[45] <= 0)
    m.Equation(x[92] - 24*x[46] <= 0)
    m.Equation(x[93] - 24*x[47] <= 0)
    m.Equation(x[94] - 24*x[48] <= 0)
    m.Equation(x[95] - 24*x[49] <= 0)
    m.Equation(x[96] - 24*x[50] <= 0)
    m.Equation(x[97] - 24*x[51] <= 0)
    m.Equation(x[98] - 24*x[52] <= 0)
    m.Equation(x[99] - 24*x[53] <= 0)
    m.Equation(x[100] - 24*x[54] <= 0)
    m.Equation(x[101] - 24*x[55] <= 0)
    m.Equation(x[102] - 24*x[56] <= 0)
    m.Equation(x[103] - 24*x[57] <= 0)
    m.Equation(x[59] - x[58] + x[73] - x[90] <= -800)
    m.Equation(x[60] - x[59] + x[70] - x[91] <= -3100)
    m.Equation(x[61] - x[60] - x[92] <= -50)
    m.Equation(x[62] - x[61] + x[67] - x[93] <= -40)
    m.Equation(x[63] - x[62] + x[64] - x[94] <= -900)
    m.Equation(-x[63] - x[95] <= -40)
    m.Equation(x[65] - x[64] - x[96] <= -7150)
    m.Equation(x[66] - x[65] <= -4800)
    m.Equation(-x[66] - x[97] <= -3000)
    m.Equation(x[68] - x[67] - x[98] <= -250)
    m.Equation(x[69] - x[68] - x[99] <= -400)
    m.Equation(-x[69] - x[100] <= -1000)
    m.Equation(x[71] - x[70] - x[101] <= -4000)
    m.Equation(x[72] - x[71] - x[102] <= -90)
    m.Equation(-x[72] <= -700)
    m.Equation(-x[73] - x[103] <= -24)
    m.Equation(x[0] + 0.000833*x[58] + 8.3e-05*x[74] <= 8)
    m.Equation(x[1] + 0.000833*x[59] + 8.3e-05*x[75] <= 8)
    m.Equation(x[2] + 0.000833*x[60] + 8.3e-05*x[76] <= 8)
    m.Equation(x[3] + 0.000833*x[61] + 8.3e-05*x[77] <= 8)
    m.Equation(x[4] + 0.000833*x[62] + 8.3e-05*x[78] <= 1)
    m.Equation(x[5] + 0.000833*x[63] + 8.3e-05*x[79] <= 1)
    m.Equation(x[6] + 0.000833*x[64] + 8.3e-05*x[80] <= 13)
    m.Equation(x[7] + 0.000833*x[65] + 8.3e-05*x[81] <= 13)
    m.Equation(x[8] + 0.000833*x[66] + 8.3e-05*x[82] <= 1)
    m.Equation(x[9] + 0.000833*x[67] + 8.3e-05*x[83] <= 1)
    m.Equation(x[10] + 0.000833*x[68] + 8.3e-05*x[84] <= 13)
    m.Equation(x[11] + 0.000833*x[69] + 8.3e-05*x[85] <= 13)
    m.Equation(x[12] + 0.000833*x[70] + 8.3e-05*x[86] <= 8)
    m.Equation(x[13] + 0.000833*x[71] + 8.3e-05*x[87] <= 8)
    m.Equation(x[14] + 0.000833*x[72] + 8.3e-05*x[88] <= 2)
    m.Equation(x[15] + 0.000833*x[73] + 8.3e-05*x[89] <= 2)
    m.Minimize(43000*x[16] + 43000*x[17] + 43000*x[18] + 43000*x[19] + 43000*x[20] + 43000*x[21] + 43000*x[22]
        + 43000*x[23] + 43000*x[24] + 43000*x[25] + 43000*x[26] + 43000*x[27] + 43000*x[28] + 43000*x[29]
        + 58000*x[30] + 58000*x[31] + 58000*x[32] + 59000*x[33] + 59000*x[34] + 59000*x[35] + 59000*x[36]
        + 60000*x[37] + 59000*x[38] + 59000*x[39] + 59000*x[40] + 58000*x[41] + 58000*x[42] + 58000*x[43]
        + 10000*x[44] + 10000*x[45] + 10000*x[46] + 10000*x[47] + 10000*x[48] + 10000*x[49] + 10000*x[50]
        + 10000*x[51] + 10000*x[52] + 10000*x[53] + 10000*x[54] + 10000*x[55] + 10000*x[56] + 10000*x[57]
        + 24.5645*x[58] + 20.3962*x[59] + 14.1693*x[60] + 50.2605*x[61] + 58.0423*x[62] + 36.6095*x[63]
        + 39.201*x[64] + 48.034*x[65] + 29.4336*x[66] + 36.0182*x[67] + 18.7245*x[68] + 30.3169*x[69]
        + 5.3655*x[70] + 25.55*x[71] + 20.7977*x[72] + 1.825*x[73] + 2.45645*x[74] + 2.03962*x[75]
        + 1.41693*x[76] + 5.02605*x[77] + 5.80423*x[78] + 3.66095*x[79] + 3.9201*x[80] + 4.8034*x[81]
        + 2.94336*x[82] + 3.60182*x[83] + 1.87245*x[84] + 3.03169*x[85] + 0.53655*x[86] + 2.555*x[87]
        + 2.07977*x[88] + 0.1825*x[89])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
