"""heatexch_gen1

Set:          X2, MINLPLib
Application:  Heat Exchanger Network
Type:         MINLP, minimize
Solver size:  156 variables (12 integer), 120 equations, 44 slacks
Model:        112 variables, 120 constraints (76 equalities), 276 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; nonlinear constraints; functions: log division
Reference:    154895.933, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       heatexch_gen1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(650, lb=370, ub=650) for _ in range(2)]
    x += [m.Var(590, lb=370, ub=590) for _ in range(2)]
    x += [m.Var(410, lb=410, ub=650) for _ in range(2)]
    x += [m.Var(350, lb=350, ub=500) for _ in range(2)]
    x += [m.Var(2800, lb=0) for _ in range(2)]
    x += [m.Var(1950, lb=0) for _ in range(2)]
    x += [m.Var(3600, lb=0) for _ in range(2)]
    x += [m.Var(1950, lb=0) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(4)]
    x += [m.Var(240, lb=10) for _ in range(3)]
    x += [m.Var(300, lb=10) for _ in range(3)]
    x += [m.Var(180, lb=10) for _ in range(3)]
    x += [m.Var(240, lb=10) for _ in range(3)]
    x.append(m.Var(330, lb=10))
    x += [m.Var(270, lb=10) for _ in range(2)]
    x.append(m.Var(330, lb=10))
    x += [m.Var(10, lb=0, ub=10) for _ in range(4)]
    x += [m.Var(20, lb=0, ub=20) for _ in range(4)]
    x += [m.Var(15, lb=0, ub=15) for _ in range(2)]
    x += [m.Var(13, lb=0, ub=13) for _ in range(2)]
    x += [m.Var(15, lb=0, ub=15) for _ in range(2)]
    x += [m.Var(13, lb=0, ub=13) for _ in range(2)]
    x += [m.Var(650, lb=370, ub=650) for _ in range(4)]
    x += [m.Var(590, lb=370, ub=590) for _ in range(4)]
    x += [m.Var(410, lb=410, ub=650) for _ in range(2)]
    x += [m.Var(350, lb=350, ub=500) for _ in range(2)]
    x += [m.Var(410, lb=410, ub=650) for _ in range(2)]
    x += [m.Var(350, lb=350, ub=500) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(12)]
    x.append(m.Var(650, lb=370, ub=650))
    x.append(m.Var(590, lb=370, ub=590))
    x.append(m.Var(410, lb=410, ub=650))
    x.append(m.Var(350, lb=350, ub=500))
    x += [m.Var(0, lb=0) for _ in range(16)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    m.Equation(x[8] - x[36]*(x[0] - x[52]) == 0)
    m.Equation(x[9] - x[37]*(x[1] - x[53]) == 0)
    m.Equation(x[10] - x[38]*(x[0] - x[54]) == 0)
    m.Equation(x[11] - x[39]*(x[1] - x[55]) == 0)
    m.Equation(x[12] - x[40]*(x[2] - x[56]) == 0)
    m.Equation(x[13] - x[41]*(x[3] - x[57]) == 0)
    m.Equation(x[14] - x[42]*(x[2] - x[58]) == 0)
    m.Equation(x[15] - x[43]*(x[3] - x[59]) == 0)
    m.Equation(x[8] - x[44]*(x[60] - x[4]) == 0)
    m.Equation(x[9] - x[45]*(x[61] - x[5]) == 0)
    m.Equation(x[10] - x[46]*(x[62] - x[6]) == 0)
    m.Equation(x[11] - x[47]*(x[63] - x[7]) == 0)
    m.Equation(x[12] - x[48]*(x[64] - x[4]) == 0)
    m.Equation(x[13] - x[49]*(x[65] - x[5]) == 0)
    m.Equation(x[14] - x[50]*(x[66] - x[6]) == 0)
    m.Equation(x[15] - x[51]*(x[67] - x[7]) == 0)
    m.Equation(10*x[1] - x[36]*x[52] - x[38]*x[54] == 0)
    m.Equation(10*x[80] - x[37]*x[53] - x[39]*x[55] == 0)
    m.Equation(20*x[3] - x[40]*x[56] - x[42]*x[58] == 0)
    m.Equation(20*x[81] - x[41]*x[57] - x[43]*x[59] == 0)
    m.Equation(15*x[82] - x[44]*x[60] - x[48]*x[64] == 0)
    m.Equation(15*x[4] - x[45]*x[61] - x[49]*x[65] == 0)
    m.Equation(13*x[83] - x[46]*x[62] - x[50]*x[66] == 0)
    m.Equation(13*x[6] - x[47]*x[63] - x[51]*x[67] == 0)
    m.Equation(x[68] - (x[20] - x[21])/m.log(x[20]/(x[21] + 1e-06)) == 0)
    m.Equation(x[69] - (x[21] - x[22])/m.log(x[21]/(x[22] + 1e-06)) == 0)
    m.Equation(x[70] - (x[23] - x[24])/m.log(x[23]/(x[24] + 1e-06)) == 0)
    m.Equation(x[71] - (x[24] - x[25])/m.log(x[24]/(x[25] + 1e-06)) == 0)
    m.Equation(x[72] - (x[26] - x[27])/m.log(x[26]/(x[27] + 1e-06)) == 0)
    m.Equation(x[73] - (x[27] - x[28])/m.log(x[27]/(x[28] + 1e-06)) == 0)
    m.Equation(x[74] - (x[29] - x[30])/m.log(x[29]/(x[30] + 1e-06)) == 0)
    m.Equation(x[75] - (x[30] - x[31])/m.log(x[30]/(x[31] + 1e-06)) == 0)
    m.Equation(x[84] - 2*x[8]/(x[68] + 0.01) == 0)
    m.Equation(x[85] - 2*x[9]/(x[69] + 0.01) == 0)
    m.Equation(x[87] - 2*x[10]/(x[70] + 0.01) == 0)
    m.Equation(x[88] - 2*x[11]/(x[71] + 0.01) == 0)
    m.Equation(x[90] - 2*x[12]/(x[72] + 0.01) == 0)
    m.Equation(x[91] - 2*x[13]/(x[73] + 0.01) == 0)
    m.Equation(x[93] - 2*x[14]/(x[74] + 0.01) == 0)
    m.Equation(x[94] - 2*x[15]/(x[75] + 0.01) == 0)
    m.Equation(x[76] - (x[32] - 70)/m.log(0.0142857140816327*x[32]) == 0)
    m.Equation(x[77] - (x[33] - 70)/m.log(0.0142857140816327*x[33]) == 0)
    m.Equation(x[78] - (x[34] - 30)/m.log(0.0333333322222223*x[34]) == 0)
    m.Equation(x[79] - (x[35] - 180)/m.log(0.00555555552469136*x[35]) == 0)
    m.Equation(x[96] - 2*x[16]/(x[76] + 0.01) == 0)
    m.Equation(x[97] - 2*x[17]/(x[77] + 0.01) == 0)
    m.Equation(x[98] - 1.2*x[18]/(x[78] + 0.01) == 0)
    m.Equation(x[99] - 1.2*x[19]/(x[79] + 0.01) == 0)
    m.Equation(10*x[0] - 10*x[1] - x[8] - x[10] == 0)
    m.Equation(10*x[1] - x[9] - x[11] - 10*x[80] == 0)
    m.Equation(20*x[2] - 20*x[3] - x[12] - x[14] == 0)
    m.Equation(20*x[3] - x[13] - x[15] - 20*x[81] == 0)
    m.Equation(15*x[82] - 15*x[4] - x[8] - x[12] == 0)
    m.Equation(15*x[4] - 15*x[5] - x[9] - x[13] == 0)
    m.Equation(13*x[83] - 13*x[6] - x[10] - x[14] == 0)
    m.Equation(13*x[6] - 13*x[7] - x[11] - x[15] == 0)
    m.Equation(10*x[80] - x[16] == 3700)
    m.Equation(20*x[81] - x[17] == 7400)
    m.Equation(-x[8] - x[9] - x[10] - x[11] - x[16] == -2800)
    m.Equation(-x[12] - x[13] - x[14] - x[15] - x[17] == -4400)
    m.Equation(-x[18] - 15*x[82] == -9750)
    m.Equation(-x[19] - 13*x[83] == -6500)
    m.Equation(-x[8] - x[9] - x[12] - x[13] - x[18] == -3600)
    m.Equation(-x[10] - x[11] - x[14] - x[15] - x[19] == -1950)
    m.Equation(x[0] - x[1] >= 0)
    m.Equation(x[1] - x[80] >= 0)
    m.Equation(x[2] - x[3] >= 0)
    m.Equation(x[3] - x[81] >= 0)
    m.Equation(x[82] - x[4] >= 0)
    m.Equation(x[4] - x[5] >= 0)
    m.Equation(x[83] - x[6] >= 0)
    m.Equation(x[6] - x[7] >= 0)
    m.Equation(x[80] >= 370)
    m.Equation(x[81] >= 370)
    m.Equation(-x[82] >= -650)
    m.Equation(-x[83] >= -500)
    m.Equation(-x[0] == -650)
    m.Equation(-x[2] == -590)
    m.Equation(-x[5] == -410)
    m.Equation(-x[7] == -350)
    m.Equation(-x[36] - x[38] == -10)
    m.Equation(-x[37] - x[39] == -10)
    m.Equation(-x[40] - x[42] == -20)
    m.Equation(-x[41] - x[43] == -20)
    m.Equation(-x[44] - x[48] == -15)
    m.Equation(-x[45] - x[49] == -15)
    m.Equation(-x[46] - x[50] == -13)
    m.Equation(-x[47] - x[51] == -13)
    m.Equation(x[8] - 2800*x[100] <= 0)
    m.Equation(x[9] - 2800*x[101] <= 0)
    m.Equation(x[10] - 1950*x[102] <= 0)
    m.Equation(x[11] - 1950*x[103] <= 0)
    m.Equation(x[12] - 3600*x[104] <= 0)
    m.Equation(x[13] - 3600*x[105] <= 0)
    m.Equation(x[14] - 1950*x[106] <= 0)
    m.Equation(x[15] - 1950*x[107] <= 0)
    m.Equation(x[18] - 3600*x[110] <= 0)
    m.Equation(x[19] - 1950*x[111] <= 0)
    m.Equation(x[16] - 2800*x[108] <= 0)
    m.Equation(x[17] - 4400*x[109] <= 0)
    m.Equation(x[20] - x[0] + x[82] + 280*x[100] <= 280)
    m.Equation(x[4] - x[1] + x[21] + 280*x[101] <= 280)
    m.Equation(x[23] - x[0] + x[83] + 130*x[102] <= 130)
    m.Equation(x[6] - x[1] + x[24] + 130*x[103] <= 130)
    m.Equation(x[26] - x[2] + x[82] + 280*x[104] <= 280)
    m.Equation(x[4] - x[3] + x[27] + 280*x[105] <= 280)
    m.Equation(x[29] - x[2] + x[83] + 130*x[106] <= 130)
    m.Equation(x[6] - x[3] + x[30] + 130*x[107] <= 130)
    m.Equation(x[4] - x[1] + x[21] + 280*x[100] <= 280)
    m.Equation(x[5] + x[22] - x[80] + 280*x[101] <= 280)
    m.Equation(x[6] - x[1] + x[24] + 130*x[102] <= 130)
    m.Equation(x[7] + x[25] - x[80] + 130*x[103] <= 130)
    m.Equation(x[4] - x[3] + x[27] + 280*x[104] <= 280)
    m.Equation(x[5] + x[28] - x[81] + 280*x[105] <= 280)
    m.Equation(x[6] - x[3] + x[30] + 130*x[106] <= 130)
    m.Equation(x[7] + x[31] - x[81] + 130*x[107] <= 130)
    m.Equation(x[32] - x[80] <= -320)
    m.Equation(x[33] - x[81] <= -320)
    m.Equation(x[34] + x[82] <= 680)
    m.Equation(x[35] + x[83] <= 680)
    m.Minimize(15*x[16] + 15*x[17] + 80*x[18] + 80*x[19] + 150*x[84] + 150*x[85] + 150*x[86] + 150*x[87] + 150*x[88]
        + 150*x[89] + 150*x[90] + 150*x[91] + 150*x[92] + 150*x[93] + 150*x[94] + 150*x[95] + 150*x[96]
        + 150*x[97] + 150*x[98] + 150*x[99] + 5500*x[100] + 5500*x[101] + 5500*x[102] + 5500*x[103]
        + 5500*x[104] + 5500*x[105] + 5500*x[106] + 5500*x[107] + 5500*x[108] + 5500*x[109] + 5500*x[110]
        + 5500*x[111])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
