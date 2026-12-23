"""QPLIB_0698

Set:          Q2, QPLIB
Application:  quadratic program submitted to QPLIB; application not documented by the source
Type:         MINLP, minimize
Solver size:  243 variables (55 integer), 141 equations, 125 slacks
Model:        118 variables, 141 constraints (16 equalities), 787 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    1086187.137, best known (QPLIB qplib.solu)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       QPLIB_0698.qplib
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=20) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=50) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=47.5) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=28) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=100) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=30) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=25) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=300.5) for _ in range(16)]
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=47.5))
    x.append(m.Var(0, lb=0, ub=28))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=30))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=12))
    x.append(m.Var(0, lb=0, ub=175))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=1200))
    x.append(m.Var(0, lb=0, ub=227.5))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=1080))
    x.append(m.Var(0, lb=0, ub=17.5))
    x.append(m.Var(0, lb=0, ub=2000))
    x.append(m.Var(0, lb=0, ub=360))
    x += [m.Var(0, lb=0, ub=1400) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(55)]
    m.Equation(-x[0] - x[1] - x[2] - x[3] - x[44] <= -20)
    m.Equation(-x[4] - x[5] - x[6] - x[7] - x[45] <= -50)
    m.Equation(-x[8] - x[9] - x[10] - x[11] - x[46] <= -47.5)
    m.Equation(-x[12] - x[13] - x[14] - x[15] - x[47] <= -28)
    m.Equation(-x[16] - x[17] - x[18] - x[19] - x[48] <= -100)
    m.Equation(-x[20] - x[21] - x[22] - x[23] - x[49] <= -30)
    m.Equation(-x[24] - x[25] - x[26] - x[27] - x[50] <= -25)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[44] <= 20)
    m.Equation(x[4] + x[5] + x[6] + x[7] + x[45] <= 50)
    m.Equation(x[8] + x[9] + x[10] + x[11] + x[46] <= 47.5)
    m.Equation(x[12] + x[13] + x[14] + x[15] + x[47] <= 28)
    m.Equation(x[16] + x[17] + x[18] + x[19] + x[48] <= 100)
    m.Equation(x[20] + x[21] + x[22] + x[23] + x[49] <= 30)
    m.Equation(x[24] + x[25] + x[26] + x[27] + x[50] <= 25)
    m.Equation(x[28] + x[32] + x[33] + x[34] - 300.5*x[114] <= 0)
    m.Equation(x[29] + x[35] + x[36] + x[37] - 300.5*x[115] <= 0)
    m.Equation(x[30] + x[38] + x[39] + x[40] - 300.5*x[116] <= 0)
    m.Equation(x[31] + x[41] + x[42] + x[43] - 300.5*x[117] <= 0)
    m.Equation(-x[28] - x[29] - x[30] - x[31] - x[44] - x[45] - x[46] - x[47] - x[48] - x[49] - x[50] <= -300.5)
    m.Equation(x[28] + x[29] + x[30] + x[31] + x[44] + x[45] + x[46] + x[47] + x[48] + x[49] + x[50] <= 300.5)
    m.Equation(x[0] + x[4] + x[8] + x[12] + x[16] + x[20] + x[24] - x[28] - x[32] - x[33] - x[34] + x[35] + x[38]
        + x[41] == 0)
    m.Equation(x[1] + x[5] + x[9] + x[13] + x[17] + x[21] + x[25] - x[29] + x[32] - x[35] - x[36] - x[37] + x[39]
        + x[42] == 0)
    m.Equation(x[2] + x[6] + x[10] + x[14] + x[18] + x[22] + x[26] - x[30] + x[33] + x[36] - x[38] - x[39] - x[40]
        + x[43] == 0)
    m.Equation(x[3] + x[7] + x[11] + x[15] + x[19] + x[23] + x[27] - x[31] + x[34] + x[37] + x[40] - x[41] - x[42]
        - x[43] == 0)
    m.Equation(x[0] - 0.2*x[63] >= 0)
    m.Equation(x[1] - 0.2*x[64] >= 0)
    m.Equation(x[2] - 0.2*x[65] >= 0)
    m.Equation(x[3] - 0.2*x[66] >= 0)
    m.Equation(x[4] - 0.2*x[67] >= 0)
    m.Equation(x[5] - 0.2*x[68] >= 0)
    m.Equation(x[6] - 0.2*x[69] >= 0)
    m.Equation(x[7] - 0.2*x[70] >= 0)
    m.Equation(x[8] - 0.2*x[71] >= 0)
    m.Equation(x[9] - 0.2*x[72] >= 0)
    m.Equation(x[10] - 0.2*x[73] >= 0)
    m.Equation(x[11] - 0.2*x[74] >= 0)
    m.Equation(x[12] - 0.2*x[75] >= 0)
    m.Equation(x[13] - 0.2*x[76] >= 0)
    m.Equation(x[14] - 0.2*x[77] >= 0)
    m.Equation(x[15] - 0.2*x[78] >= 0)
    m.Equation(x[16] - 0.2*x[79] >= 0)
    m.Equation(x[17] - 0.2*x[80] >= 0)
    m.Equation(x[18] - 0.2*x[81] >= 0)
    m.Equation(x[19] - 0.2*x[82] >= 0)
    m.Equation(x[20] - 0.2*x[83] >= 0)
    m.Equation(x[21] - 0.2*x[84] >= 0)
    m.Equation(x[22] - 0.2*x[85] >= 0)
    m.Equation(x[23] - 0.2*x[86] >= 0)
    m.Equation(x[24] - 0.2*x[87] >= 0)
    m.Equation(x[25] - 0.2*x[88] >= 0)
    m.Equation(x[26] - 0.2*x[89] >= 0)
    m.Equation(x[27] - 0.2*x[90] >= 0)
    m.Equation(x[0] - 20*x[63] <= 0)
    m.Equation(x[1] - 20*x[64] <= 0)
    m.Equation(x[2] - 20*x[65] <= 0)
    m.Equation(x[3] - 20*x[66] <= 0)
    m.Equation(x[4] - 50*x[67] <= 0)
    m.Equation(x[5] - 50*x[68] <= 0)
    m.Equation(x[6] - 50*x[69] <= 0)
    m.Equation(x[7] - 50*x[70] <= 0)
    m.Equation(x[8] - 47.5*x[71] <= 0)
    m.Equation(x[9] - 47.5*x[72] <= 0)
    m.Equation(x[10] - 47.5*x[73] <= 0)
    m.Equation(x[11] - 47.5*x[74] <= 0)
    m.Equation(x[12] - 28*x[75] <= 0)
    m.Equation(x[13] - 28*x[76] <= 0)
    m.Equation(x[14] - 28*x[77] <= 0)
    m.Equation(x[15] - 28*x[78] <= 0)
    m.Equation(x[16] - 100*x[79] <= 0)
    m.Equation(x[17] - 100*x[80] <= 0)
    m.Equation(x[18] - 100*x[81] <= 0)
    m.Equation(x[19] - 100*x[82] <= 0)
    m.Equation(x[20] - 30*x[83] <= 0)
    m.Equation(x[21] - 30*x[84] <= 0)
    m.Equation(x[22] - 30*x[85] <= 0)
    m.Equation(x[23] - 30*x[86] <= 0)
    m.Equation(x[24] - 25*x[87] <= 0)
    m.Equation(x[25] - 25*x[88] <= 0)
    m.Equation(x[26] - 25*x[89] <= 0)
    m.Equation(x[27] - 25*x[90] <= 0)
    m.Equation(x[28] - 0.2*x[91] >= 0)
    m.Equation(x[29] - 0.2*x[92] >= 0)
    m.Equation(x[30] - 0.2*x[93] >= 0)
    m.Equation(x[31] - 0.2*x[94] >= 0)
    m.Equation(x[28] - 300.5*x[91] <= 0)
    m.Equation(x[29] - 300.5*x[92] <= 0)
    m.Equation(x[30] - 300.5*x[93] <= 0)
    m.Equation(x[31] - 300.5*x[94] <= 0)
    m.Equation(x[44] - 0.2*x[107] >= 0)
    m.Equation(x[45] - 0.2*x[108] >= 0)
    m.Equation(x[46] - 0.2*x[109] >= 0)
    m.Equation(x[47] - 0.2*x[110] >= 0)
    m.Equation(x[48] - 0.2*x[111] >= 0)
    m.Equation(x[49] - 0.2*x[112] >= 0)
    m.Equation(x[50] - 0.2*x[113] >= 0)
    m.Equation(x[44] - 20*x[107] <= 0)
    m.Equation(x[45] - 50*x[108] <= 0)
    m.Equation(x[46] - 47.5*x[109] <= 0)
    m.Equation(x[47] - 28*x[110] <= 0)
    m.Equation(x[48] - 100*x[111] <= 0)
    m.Equation(x[49] - 30*x[112] <= 0)
    m.Equation(x[50] - 25*x[113] <= 0)
    m.Equation(x[35] - 0.2*x[98] >= 0)
    m.Equation(x[38] - 0.2*x[101] >= 0)
    m.Equation(x[41] - 0.2*x[104] >= 0)
    m.Equation(x[32] - 0.2*x[95] >= 0)
    m.Equation(x[39] - 0.2*x[102] >= 0)
    m.Equation(x[42] - 0.2*x[105] >= 0)
    m.Equation(x[33] - 0.2*x[96] >= 0)
    m.Equation(x[36] - 0.2*x[99] >= 0)
    m.Equation(x[43] - 0.2*x[106] >= 0)
    m.Equation(x[34] - 0.2*x[97] >= 0)
    m.Equation(x[37] - 0.2*x[100] >= 0)
    m.Equation(x[40] - 0.2*x[103] >= 0)
    m.Equation(x[35] - 300.5*x[98] <= 0)
    m.Equation(x[38] - 300.5*x[101] <= 0)
    m.Equation(x[41] - 300.5*x[104] <= 0)
    m.Equation(x[32] - 300.5*x[95] <= 0)
    m.Equation(x[39] - 300.5*x[102] <= 0)
    m.Equation(x[42] - 300.5*x[105] <= 0)
    m.Equation(x[33] - 300.5*x[96] <= 0)
    m.Equation(x[36] - 300.5*x[99] <= 0)
    m.Equation(x[43] - 300.5*x[106] <= 0)
    m.Equation(x[34] - 300.5*x[97] <= 0)
    m.Equation(x[37] - 300.5*x[100] <= 0)
    m.Equation(x[40] - 300.5*x[103] <= 0)
    m.Equation(x[0] + 8*x[4] + 4*x[8] + 12*x[12] + 5*x[16] + 0.5*x[20] + 10*x[24] - x[28]*x[51] - x[32]*x[51]
        - x[33]*x[51] - x[34]*x[51] + 0.01*x[35]*x[54] + 0.01*x[38]*x[57] + 0.01*x[41]*x[60] == 0)
    m.Equation(50*x[0] + 175*x[4] + 8*x[8] + 100*x[12] + 70*x[16] + 10*x[20] + 5*x[24] - x[28]*x[52] - x[32]*x[52]
        - x[33]*x[52] - x[34]*x[52] + 0.1*x[35]*x[55] + 0.1*x[38]*x[58] + 0.1*x[41]*x[61] == 0)
    m.Equation(25*x[0] + 100*x[4] + 5*x[8] + 20*x[12] + 12.5*x[16] + 2.5*x[20] + 7.5*x[24] - x[28]*x[53] - x[32]*x[53]
        - x[33]*x[53] - x[34]*x[53] + 0.05*x[35]*x[56] + 0.05*x[38]*x[59] + 0.05*x[41]*x[62] == 0)
    m.Equation(100*x[1] + 800*x[5] + 400*x[9] + 1200*x[13] + 500*x[17] + 50*x[21] + 1000*x[25] - x[29]*x[54]
        + x[32]*x[51] - x[35]*x[54] - x[36]*x[54] - x[37]*x[54] + x[39]*x[57] + x[42]*x[60] == 0)
    m.Equation(65*x[1] + 227.5*x[5] + 10.4*x[9] + 130*x[13] + 91*x[17] + 13*x[21] + 6.5*x[25] - x[29]*x[55]
        + 0.13*x[32]*x[52] - x[35]*x[55] - x[36]*x[55] - x[37]*x[55] + 0.13*x[39]*x[58] + 0.13*x[42]*x[61] == 0)
    m.Equation(50*x[1] + 200*x[5] + 10*x[9] + 40*x[13] + 25*x[17] + 5*x[21] + 15*x[25] - x[29]*x[56] + 0.1*x[32]*x[53]
        - x[35]*x[56] - x[36]*x[56] - x[37]*x[56] + 0.1*x[39]*x[59] + 0.1*x[42]*x[62] == 0)
    m.Equation(90*x[2] + 720*x[6] + 360*x[10] + 1080*x[14] + 450*x[18] + 45*x[22] + 900*x[26] - x[30]*x[57]
        + 0.9*x[33]*x[51] + 0.9*x[36]*x[54] - x[38]*x[57] - x[39]*x[57] - x[40]*x[57] + 0.9*x[43]*x[60] == 0)
    m.Equation(5*x[2] + 17.5*x[6] + 0.8*x[10] + 10*x[14] + 7*x[18] + x[22] + 0.5*x[26] - x[30]*x[58]
        + 0.01*x[33]*x[52] + 0.01*x[36]*x[55] - x[38]*x[58] - x[39]*x[58] - x[40]*x[58] + 0.01*x[43]*x[61] == 0)
    m.Equation(500*x[2] + 2000*x[6] + 100*x[10] + 400*x[14] + 250*x[18] + 50*x[22] + 150*x[26] - x[30]*x[59]
        + x[33]*x[53] + x[36]*x[56] - x[38]*x[59] - x[39]*x[59] - x[40]*x[59] + x[43]*x[62] == 0)
    m.Equation(30*x[3] + 240*x[7] + 120*x[11] + 360*x[15] + 150*x[19] + 15*x[23] + 300*x[27] - x[31]*x[60]
        + 0.3*x[34]*x[51] + 0.3*x[37]*x[54] + 0.3*x[40]*x[57] - x[41]*x[60] - x[42]*x[60] - x[43]*x[60] == 0)
    m.Equation(400*x[3] + 1400*x[7] + 64*x[11] + 800*x[15] + 560*x[19] + 80*x[23] + 40*x[27] - x[31]*x[61]
        + 0.8*x[34]*x[52] + 0.8*x[37]*x[55] + 0.8*x[40]*x[58] - x[41]*x[61] - x[42]*x[61] - x[43]*x[61] == 0)
    m.Equation(350*x[3] + 1400*x[7] + 70*x[11] + 280*x[15] + 175*x[19] + 35*x[23] + 105*x[27] - x[31]*x[62]
        + 0.7*x[34]*x[53] + 0.7*x[37]*x[56] + 0.7*x[40]*x[59] - x[41]*x[62] - x[42]*x[62] - x[43]*x[62] == 0)
    m.Equation(95*x[44] - 5*x[28] - 5*x[29] - 5*x[30] - 5*x[31] + 795*x[45] + 395*x[46] + 1195*x[47] + 495*x[48]
        + 45*x[49] + 995*x[50] + x[28]*x[51] + x[29]*x[54] + x[30]*x[57] + x[31]*x[60] <= 0)
    m.Equation(495*x[44] - 5*x[28] - 5*x[29] - 5*x[30] - 5*x[31] + 1745*x[45] + 75*x[46] + 995*x[47] + 695*x[48]
        + 95*x[49] + 45*x[50] + x[28]*x[52] + x[29]*x[55] + x[30]*x[58] + x[31]*x[61] <= 0)
    m.Equation(490*x[44] - 10*x[28] - 10*x[29] - 10*x[30] - 10*x[31] + 1990*x[45] + 90*x[46] + 390*x[47] + 240*x[48]
        + 40*x[49] + 140*x[50] + x[28]*x[53] + x[29]*x[56] + x[30]*x[59] + x[31]*x[62] <= 0)
    t0 = m.Intermediate(75.07083333*x[0] + 150.1416667*x[1] + 280.2644444*x[2] + 245.2313889*x[3] + 55.05194444*x[4]
        + 125.1180556*x[5] + 260.2455556*x[6] + 215.2030556*x[7] + 30.02833333*x[8] + 115.1086111*x[9]
        + 240.2266667*x[10] + 220.2077778*x[11] + 55.05194444*x[12] + 140.1322222*x[13]
        + 245.2313889*x[14] + 245.2313889*x[15] + 55.05194444*x[16] + 40.03777778*x[17]
        + 150.1416667*x[18] + 150.1416667*x[19] + 40.03777778*x[20] + 120.1133333*x[21]
        + 230.2172222*x[22] + 230.2172222*x[23] + 30.02833333*x[24] + 60.05666667*x[25]
        + 175.1652778*x[26] + 165.1558333*x[27] + 1177.970833*x[28] + 2975.275556*x[29]
        + 1263.051111*x[30] + 1293.079444*x[31] + 1182.975556*x[32] + 1313.098333*x[33]
        + 1293.079444*x[34] + 2975.275556*x[35] + 3025.322778*x[36] + 2995.294444*x[37]
        + 1313.098333*x[38] + 1233.022778*x[39] + 1213.003889*x[40] + 1293.079444*x[41]
        + 1202.994444*x[42] + 1213.003889*x[43] + 150.1416667*x[44] + 135.1275*x[45] + 100.0944444*x[46]
        + 90.085*x[47] + 40.03777778*x[48] + 70.06611111*x[49] + 45.0425*x[50] + 9345*x[63] + 18690*x[64]
        + 34888*x[65] + 30527*x[66] + 6853*x[67] + 15575*x[68] + 32396*x[69] + 26789*x[70] + 3738*x[71]
        + 14329*x[72] + 29904*x[73] + 27412*x[74] + 6853*x[75] + 17444*x[76] + 30527*x[77] + 30527*x[78]
        + 6853*x[79] + 4984*x[80] + 18690*x[81] + 18690*x[82] + 4984*x[83] + 14952*x[84] + 28658*x[85]
        + 28658*x[86] + 3738*x[87] + 7476*x[88] + 21805*x[89] + 20559*x[90] + 9345*x[91])
    t1 = m.Intermediate(9968*x[92] + 19936*x[93] + 23674*x[94] + 9968*x[95] + 26166*x[96] + 23674*x[97] + 9968*x[98]
        + 16198*x[99] + 12460*x[100] + 26166*x[101] + 16198*x[102] + 13706*x[103] + 23674*x[104]
        + 12460*x[105] + 13706*x[106] + 18690*x[107] + 16821*x[108] + 12460*x[109] + 11214*x[110]
        + 4984*x[111] + 8722*x[112] + 5607*x[113] + 13972*x[114] + 36676*x[115] + 13972*x[116]
        + 13972*x[117])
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
