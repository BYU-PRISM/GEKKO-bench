"""heatexch_gen2

Set:          X2, MINLPLib
Application:  Heat Exchanger Network
Type:         MINLP, minimize
Solver size:  208 variables (16 integer), 166 equations, 60 slacks
Model:        148 variables, 166 constraints (106 equalities), 348 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; nonlinear constraints; functions: log division
              powers
Reference:    635838.8464, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       heatexch_gen2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(500, lb=320, ub=500) for _ in range(2)]
    x += [m.Var(480, lb=380, ub=480) for _ in range(2)]
    x += [m.Var(460, lb=360, ub=460) for _ in range(2)]
    x += [m.Var(380, lb=360, ub=380) for _ in range(2)]
    x += [m.Var(380, lb=320, ub=380) for _ in range(2)]
    x += [m.Var(290, lb=290, ub=660) for _ in range(2)]
    x += [m.Var(1080, lb=0) for _ in range(2)]
    x += [m.Var(400, lb=0) for _ in range(2)]
    x += [m.Var(600, lb=0) for _ in range(2)]
    x += [m.Var(400, lb=0) for _ in range(2)]
    x += [m.Var(720, lb=0) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(6)]
    x += [m.Var(210, lb=10) for _ in range(3)]
    x += [m.Var(190, lb=10) for _ in range(3)]
    x += [m.Var(170, lb=10) for _ in range(3)]
    x += [m.Var(90, lb=10) for _ in range(6)]
    x.append(m.Var(180, lb=10))
    x.append(m.Var(160, lb=10))
    x.append(m.Var(140, lb=10))
    x += [m.Var(60, lb=10) for _ in range(2)]
    x.append(m.Var(410, lb=10))
    x += [m.Var(6, lb=0, ub=6) for _ in range(2)]
    x += [m.Var(4, lb=0, ub=4) for _ in range(2)]
    x += [m.Var(6, lb=0, ub=6) for _ in range(2)]
    x += [m.Var(20, lb=0, ub=20) for _ in range(2)]
    x += [m.Var(12, lb=0, ub=12) for _ in range(2)]
    x += [m.Var(18, lb=0, ub=18) for _ in range(10)]
    x += [m.Var(500, lb=320, ub=500) for _ in range(2)]
    x += [m.Var(480, lb=380, ub=480) for _ in range(2)]
    x += [m.Var(460, lb=360, ub=460) for _ in range(2)]
    x += [m.Var(380, lb=360, ub=380) for _ in range(2)]
    x += [m.Var(380, lb=320, ub=380) for _ in range(2)]
    x += [m.Var(290, lb=290, ub=660) for _ in range(10)]
    x += [m.Var(0, lb=0) for _ in range(37)]
    x.append(m.Var(500, lb=320, ub=500))
    x.append(m.Var(480, lb=380, ub=480))
    x.append(m.Var(460, lb=360, ub=460))
    x.append(m.Var(380, lb=360, ub=380))
    x.append(m.Var(380, lb=320, ub=380))
    x.append(m.Var(290, lb=290, ub=660))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(16)]
    m.Equation(x[12] - x[49]*(x[0] - x[69]) == 0)
    m.Equation(x[13] - x[50]*(x[1] - x[70]) == 0)
    m.Equation(x[14] - x[51]*(x[2] - x[71]) == 0)
    m.Equation(x[15] - x[52]*(x[3] - x[72]) == 0)
    m.Equation(x[16] - x[53]*(x[4] - x[73]) == 0)
    m.Equation(x[17] - x[54]*(x[5] - x[74]) == 0)
    m.Equation(x[18] - x[55]*(x[6] - x[75]) == 0)
    m.Equation(x[19] - x[56]*(x[7] - x[76]) == 0)
    m.Equation(x[20] - x[57]*(x[8] - x[77]) == 0)
    m.Equation(x[21] - x[58]*(x[9] - x[78]) == 0)
    m.Equation(x[12] - x[59]*(x[79] - x[10]) == 0)
    m.Equation(x[13] - x[60]*(x[80] - x[11]) == 0)
    m.Equation(x[14] - x[61]*(x[81] - x[10]) == 0)
    m.Equation(x[15] - x[62]*(x[82] - x[11]) == 0)
    m.Equation(x[16] - x[63]*(x[83] - x[10]) == 0)
    m.Equation(x[17] - x[64]*(x[84] - x[11]) == 0)
    m.Equation(x[18] - x[65]*(x[85] - x[10]) == 0)
    m.Equation(x[19] - x[66]*(x[86] - x[11]) == 0)
    m.Equation(x[20] - x[67]*(x[87] - x[10]) == 0)
    m.Equation(x[21] - x[68]*(x[88] - x[11]) == 0)
    m.Equation(6*x[1] - x[49]*x[69] == 0)
    m.Equation(6*x[126] - x[50]*x[70] == 0)
    m.Equation(4*x[3] - x[51]*x[71] == 0)
    m.Equation(4*x[127] - x[52]*x[72] == 0)
    m.Equation(6*x[5] - x[53]*x[73] == 0)
    m.Equation(6*x[128] - x[54]*x[74] == 0)
    m.Equation(20*x[7] - x[55]*x[75] == 0)
    m.Equation(20*x[129] - x[56]*x[76] == 0)
    m.Equation(12*x[9] - x[57]*x[77] == 0)
    m.Equation(12*x[130] - x[58]*x[78] == 0)
    m.Equation(18*x[131] - x[59]*x[79] - x[61]*x[81] - x[63]*x[83] - x[65]*x[85] - x[67]*x[87] == 0)
    m.Equation(18*x[10] - x[60]*x[80] - x[62]*x[82] - x[64]*x[84] - x[66]*x[86] - x[68]*x[88] == 0)
    m.Equation(x[89] - (x[28] - x[29])/m.log(x[28]/(x[29] + 1e-06)) == 0)
    m.Equation(x[90] - (x[29] - x[30])/m.log(x[29]/(x[30] + 1e-06)) == 0)
    m.Equation(x[91] - (x[31] - x[32])/m.log(x[31]/(x[32] + 1e-06)) == 0)
    m.Equation(x[92] - (x[32] - x[33])/m.log(x[32]/(x[33] + 1e-06)) == 0)
    m.Equation(x[93] - (x[34] - x[35])/m.log(x[34]/(x[35] + 1e-06)) == 0)
    m.Equation(x[94] - (x[35] - x[36])/m.log(x[35]/(x[36] + 1e-06)) == 0)
    m.Equation(x[95] - (x[37] - x[38])/m.log(x[37]/(x[38] + 1e-06)) == 0)
    m.Equation(x[96] - (x[38] - x[39])/m.log(x[38]/(x[39] + 1e-06)) == 0)
    m.Equation(x[97] - (x[40] - x[41])/m.log(x[40]/(x[41] + 1e-06)) == 0)
    m.Equation(x[98] - (x[41] - x[42])/m.log(x[41]/(x[42] + 1e-06)) == 0)
    m.Equation(x[105] - x[12]/(x[89] + 0.01) == 0)
    m.Equation(x[106] - x[13]/(x[90] + 0.01) == 0)
    m.Equation(x[108] - x[14]/(x[91] + 0.01) == 0)
    m.Equation(x[109] - x[15]/(x[92] + 0.01) == 0)
    m.Equation(x[111] - x[16]/(x[93] + 0.01) == 0)
    m.Equation(x[112] - x[17]/(x[94] + 0.01) == 0)
    m.Equation(x[114] - x[18]/(x[95] + 0.01) == 0)
    m.Equation(x[115] - x[19]/(x[96] + 0.01) == 0)
    m.Equation(x[117] - x[20]/(x[97] + 0.01) == 0)
    m.Equation(x[118] - x[21]/(x[98] + 0.01) == 0)
    m.Equation(x[99] - (x[43] - 20)/m.log(0.0499999975000001*x[43]) == 0)
    m.Equation(x[100] - (x[44] - 80)/m.log(0.01249999984375*x[44]) == 0)
    m.Equation(x[101] - (x[45] - 60)/m.log(0.0166666663888889*x[45]) == 0)
    m.Equation(x[102] - (x[46] - 60)/m.log(0.0166666663888889*x[46]) == 0)
    m.Equation(x[103] - (x[47] - 20)/m.log(0.0499999975000001*x[47]) == 0)
    m.Equation(x[104] - (x[48] - 40)/m.log(0.024999999375*x[48]) == 0)
    m.Equation(x[120] - x[22]/(x[99] + 0.01) == 0)
    m.Equation(x[121] - x[23]/(x[100] + 0.01) == 0)
    m.Equation(x[122] - x[24]/(x[101] + 0.01) == 0)
    m.Equation(x[123] - x[25]/(x[102] + 0.01) == 0)
    m.Equation(x[124] - x[26]/(x[103] + 0.01) == 0)
    m.Equation(x[125] - x[27]/(x[104] + 0.01) == 0)
    m.Equation(6*x[0] - 6*x[1] - x[12] == 0)
    m.Equation(6*x[1] - x[13] - 6*x[126] == 0)
    m.Equation(4*x[2] - 4*x[3] - x[14] == 0)
    m.Equation(4*x[3] - x[15] - 4*x[127] == 0)
    m.Equation(6*x[4] - 6*x[5] - x[16] == 0)
    m.Equation(6*x[5] - x[17] - 6*x[128] == 0)
    m.Equation(20*x[6] - 20*x[7] - x[18] == 0)
    m.Equation(20*x[7] - x[19] - 20*x[129] == 0)
    m.Equation(12*x[8] - 12*x[9] - x[20] == 0)
    m.Equation(12*x[9] - x[21] - 12*x[130] == 0)
    m.Equation(18*x[131] - 18*x[10] - x[12] - x[14] - x[16] - x[18] - x[20] == 0)
    m.Equation(18*x[10] - 18*x[11] - x[13] - x[15] - x[17] - x[19] - x[21] == 0)
    m.Equation(6*x[126] - x[22] == 1920)
    m.Equation(4*x[127] - x[23] == 1520)
    m.Equation(6*x[128] - x[24] == 2160)
    m.Equation(20*x[129] - x[25] == 7200)
    m.Equation(12*x[130] - x[26] == 3840)
    m.Equation(-x[12] - x[13] - x[22] == -1080)
    m.Equation(-x[14] - x[15] - x[23] == -400)
    m.Equation(-x[16] - x[17] - x[24] == -600)
    m.Equation(-x[18] - x[19] - x[25] == -400)
    m.Equation(-x[20] - x[21] - x[26] == -720)
    m.Equation(-x[27] - 18*x[131] == -11880)
    m.Equation(-x[12] - x[13] - x[14] - x[15] - x[16] - x[17] - x[18] - x[19] - x[20] - x[21] - x[27] == -6660)
    m.Equation(x[0] - x[1] >= 0)
    m.Equation(x[1] - x[126] >= 0)
    m.Equation(x[2] - x[3] >= 0)
    m.Equation(x[3] - x[127] >= 0)
    m.Equation(x[4] - x[5] >= 0)
    m.Equation(x[5] - x[128] >= 0)
    m.Equation(x[6] - x[7] >= 0)
    m.Equation(x[7] - x[129] >= 0)
    m.Equation(x[8] - x[9] >= 0)
    m.Equation(x[9] - x[130] >= 0)
    m.Equation(x[131] - x[10] >= 0)
    m.Equation(x[10] - x[11] >= 0)
    m.Equation(x[126] >= 320)
    m.Equation(x[127] >= 380)
    m.Equation(x[128] >= 360)
    m.Equation(x[129] >= 360)
    m.Equation(x[130] >= 320)
    m.Equation(-x[131] >= -660)
    m.Equation(-x[0] == -500)
    m.Equation(-x[2] == -480)
    m.Equation(-x[4] == -460)
    m.Equation(-x[6] == -380)
    m.Equation(-x[8] == -380)
    m.Equation(-x[11] == -290)
    m.Equation(-x[49] == -6)
    m.Equation(-x[50] == -6)
    m.Equation(-x[51] == -4)
    m.Equation(-x[52] == -4)
    m.Equation(-x[53] == -6)
    m.Equation(-x[54] == -6)
    m.Equation(-x[55] == -20)
    m.Equation(-x[56] == -20)
    m.Equation(-x[57] == -12)
    m.Equation(-x[58] == -12)
    m.Equation(-x[59] - x[61] - x[63] - x[65] - x[67] == -18)
    m.Equation(-x[60] - x[62] - x[64] - x[66] - x[68] == -18)
    m.Equation(x[12] - 1080*x[132] <= 0)
    m.Equation(x[13] - 1080*x[133] <= 0)
    m.Equation(x[14] - 400*x[134] <= 0)
    m.Equation(x[15] - 400*x[135] <= 0)
    m.Equation(x[16] - 600*x[136] <= 0)
    m.Equation(x[17] - 600*x[137] <= 0)
    m.Equation(x[18] - 400*x[138] <= 0)
    m.Equation(x[19] - 400*x[139] <= 0)
    m.Equation(x[20] - 720*x[140] <= 0)
    m.Equation(x[21] - 720*x[141] <= 0)
    m.Equation(x[27] - 6660*x[147] <= 0)
    m.Equation(x[22] - 1080*x[142] <= 0)
    m.Equation(x[23] - 400*x[143] <= 0)
    m.Equation(x[24] - 600*x[144] <= 0)
    m.Equation(x[25] - 400*x[145] <= 0)
    m.Equation(x[26] - 720*x[146] <= 0)
    m.Equation(x[28] - x[0] + x[131] + 340*x[132] <= 340)
    m.Equation(x[10] - x[1] + x[29] + 340*x[133] <= 340)
    m.Equation(x[31] - x[2] + x[131] + 280*x[134] <= 280)
    m.Equation(x[10] - x[3] + x[32] + 280*x[135] <= 280)
    m.Equation(x[34] - x[4] + x[131] + 300*x[136] <= 300)
    m.Equation(x[10] - x[5] + x[35] + 300*x[137] <= 300)
    m.Equation(x[37] - x[6] + x[131] + 300*x[138] <= 300)
    m.Equation(x[10] - x[7] + x[38] + 300*x[139] <= 300)
    m.Equation(x[40] - x[8] + x[131] + 340*x[140] <= 340)
    m.Equation(x[10] - x[9] + x[41] + 340*x[141] <= 340)
    m.Equation(x[10] - x[1] + x[29] + 340*x[132] <= 340)
    m.Equation(x[11] + x[30] - x[126] + 340*x[133] <= 340)
    m.Equation(x[10] - x[3] + x[32] + 280*x[134] <= 280)
    m.Equation(x[11] + x[33] - x[127] + 280*x[135] <= 280)
    m.Equation(x[10] - x[5] + x[35] + 300*x[136] <= 300)
    m.Equation(x[11] + x[36] - x[128] + 300*x[137] <= 300)
    m.Equation(x[10] - x[7] + x[38] + 300*x[138] <= 300)
    m.Equation(x[11] + x[39] - x[129] + 300*x[139] <= 300)
    m.Equation(x[10] - x[9] + x[41] + 340*x[140] <= 340)
    m.Equation(x[11] + x[42] - x[130] + 340*x[141] <= 340)
    m.Equation(x[43] - x[126] <= -320)
    m.Equation(x[44] - x[127] <= -320)
    m.Equation(x[45] - x[128] <= -320)
    m.Equation(x[46] - x[129] <= -320)
    m.Equation(x[47] - x[130] <= -320)
    m.Equation(x[48] + x[131] <= 700)
    m.Minimize(10*x[22] + 10*x[23] + 10*x[24] + 10*x[25] + 10*x[26] + 140*x[27] + 5500*x[132] + 5500*x[133]
        + 5500*x[134] + 5500*x[135] + 5500*x[136] + 5500*x[137] + 5500*x[138] + 5500*x[139] + 5500*x[140]
        + 5500*x[141] + 5500*x[142] + 5500*x[143] + 5500*x[144] + 5500*x[145] + 5500*x[146] + 5500*x[147]
        + 1200*(x[105] + 0.01)**0.6 + 1200*(x[106] + 0.01)**0.6 + 1200*(x[107] + 0.01)**0.6
        + 1200*(x[108] + 0.01)**0.6 + 1200*(x[109] + 0.01)**0.6 + 1200*(x[110] + 0.01)**0.6
        + 1200*(x[111] + 0.01)**0.6 + 1200*(x[112] + 0.01)**0.6 + 1200*(x[113] + 0.01)**0.6
        + 1200*(x[114] + 0.01)**0.6 + 1200*(x[115] + 0.01)**0.6 + 1200*(x[116] + 0.01)**0.6
        + 1200*(x[117] + 0.01)**0.6 + 1200*(x[118] + 0.01)**0.6 + 1200*(x[119] + 0.01)**0.6
        + 1200*(x[120] + 0.01)**0.6 + 1200*(x[121] + 0.01)**0.6 + 1200*(x[122] + 0.01)**0.6
        + 1200*(x[123] + 0.01)**0.6 + 1200*(x[124] + 0.01)**0.6 + 1200*(x[125] + 0.01)**0.6)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
