"""genpooling_meyer04

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         MINLP, minimize
Solver size:  243 variables (55 integer), 141 equations, 125 slacks
Model:        118 variables, 141 constraints (16 equalities), 583 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    1086187.137, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       genpooling_meyer04.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=300.5) for _ in range(16)]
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
    x += [m.Var(0, lb=0, ub=20) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=50) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=47.5) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=28) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=100) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=30) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=25) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=47.5))
    x.append(m.Var(0, lb=0, ub=28))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=30))
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(55)]
    m.Equation(x[28] + 8.00000000000001*x[32] + 4*x[36] + 12*x[40] + 5*x[44] + 0.5*x[48] + 10*x[52]
        + 0.01*(x[19]*x[7] + x[22]*x[10] + x[25]*x[13]) - x[16]*x[0] - x[16]*x[4] - x[16]*x[5]
        - x[16]*x[6] == 0)
    m.Equation(50*x[28] + 175*x[32] + 8*x[36] + 100*x[40] + 70*x[44] + 10*x[48] + 5*x[52]
        + 0.1*(x[20]*x[7] + x[23]*x[10] + x[26]*x[13]) - x[17]*x[0] - x[17]*x[4] - x[17]*x[5] - x[17]*x[6] == 0)
    m.Equation(25*x[28] + 100*x[32] + 5*x[36] + 20*x[40] + 12.5*x[44] + 2.5*x[48] + 7.50000000000001*x[52]
        + 0.05*(x[21]*x[7] + x[24]*x[10] + x[27]*x[13]) - x[18]*x[0] - x[18]*x[4] - x[18]*x[5]
        - x[18]*x[6] == 0)
    m.Equation(100*x[29] + 800*x[33] + 400*x[37] + 1200*x[41] + 500*x[45] + 50*x[49] + 1000*x[53] + x[16]*x[4]
        + x[22]*x[11] + x[25]*x[14] - x[19]*x[1] - x[19]*x[7] - x[19]*x[8] - x[19]*x[9] == 0)
    m.Equation(65*x[29] + 227.5*x[33] + 10.4*x[37] + 130*x[41] + 91*x[45] + 13*x[49] + 6.5*x[53]
        + 0.13*(x[17]*x[4] + x[23]*x[11] + x[26]*x[14]) - x[20]*x[1] - x[20]*x[7] - x[20]*x[8]
        - x[20]*x[9] == 0)
    m.Equation(50*x[29] + 200*x[33] + 10*x[37] + 40*x[41] + 25*x[45] + 5*x[49] + 15*x[53]
        + 0.1*(x[18]*x[4] + x[24]*x[11] + x[27]*x[14]) - x[21]*x[1] - x[21]*x[7] - x[21]*x[8] - x[21]*x[9] == 0)
    m.Equation(90*x[30] + 720*x[34] + 360*x[38] + 1080*x[42] + 450*x[46] + 45*x[50] + 900*x[54]
        + 0.9*(x[16]*x[5] + x[19]*x[8] + x[25]*x[15]) - x[22]*x[2] - x[22]*x[10] - x[22]*x[11]
        - x[22]*x[12] == 0)
    m.Equation(5*x[30] + 17.5*x[34] + 0.800000000000001*x[38] + 10*x[42] + 7.00000000000001*x[46] + x[50] + 0.5*x[54]
        + 0.01*(x[17]*x[5] + x[20]*x[8] + x[26]*x[15]) - x[23]*x[2] - x[23]*x[10] - x[23]*x[11]
        - x[23]*x[12] == 0)
    m.Equation(500*x[30] + 2000*x[34] + 100*x[38] + 400*x[42] + 250*x[46] + 50*x[50] + 150*x[54] + x[18]*x[5]
        + x[21]*x[8] + x[27]*x[15] - x[24]*x[2] - x[24]*x[10] - x[24]*x[11] - x[24]*x[12] == 0)
    m.Equation(30*x[31] + 240*x[35] + 120*x[39] + 360*x[43] + 150*x[47] + 15*x[51] + 300*x[55]
        + 0.3*(x[16]*x[6] + x[19]*x[9] + x[22]*x[12]) - x[25]*x[3] - x[25]*x[13] - x[25]*x[14]
        - x[25]*x[15] == 0)
    m.Equation(400*x[31] + 1400*x[35] + 64*x[39] + 800*x[43] + 560*x[47] + 80*x[51] + 40*x[55]
        + 0.8*(x[17]*x[6] + x[20]*x[9] + x[23]*x[12]) - x[26]*x[3] - x[26]*x[13] - x[26]*x[14]
        - x[26]*x[15] == 0)
    m.Equation(350*x[31] + 1400*x[35] + 70*x[39] + 280*x[43] + 175*x[47] + 35*x[51] + 105*x[55]
        + 0.7*(x[18]*x[6] + x[21]*x[9] + x[24]*x[12]) - x[27]*x[3] - x[27]*x[13] - x[27]*x[14]
        - x[27]*x[15] == 0)
    m.Equation(95*x[56] + 795*x[57] + 395*x[58] + 1195*x[59] + 495*x[60] + 45*x[61] + 995*x[62] + x[16]*x[0]
        + x[19]*x[1] + x[22]*x[2] + x[25]*x[3] - 5*x[0] - 5*x[1] - 5*x[2] - 5*x[3] <= 0)
    m.Equation(495*x[56] + 1745*x[57] + 75*x[58] + 995*x[59] + 695*x[60] + 95*x[61] + 45*x[62] + x[17]*x[0]
        + x[20]*x[1] + x[23]*x[2] + x[26]*x[3] - 5*x[0] - 5*x[1] - 5*x[2] - 5*x[3] <= 0)
    m.Equation(490*x[56] + 1990*x[57] + 90*x[58] + 390*x[59] + 240*x[60] + 40*x[61] + 140*x[62] + x[18]*x[0]
        + x[21]*x[1] + x[24]*x[2] + x[27]*x[3] - 10*x[0] - 10*x[1] - 10*x[2] - 10*x[3] <= 0)
    m.Equation(-x[28] - x[29] - x[30] - x[31] - x[56] <= -20)
    m.Equation(-x[32] - x[33] - x[34] - x[35] - x[57] <= -50)
    m.Equation(-x[36] - x[37] - x[38] - x[39] - x[58] <= -47.5)
    m.Equation(-x[40] - x[41] - x[42] - x[43] - x[59] <= -28)
    m.Equation(-x[44] - x[45] - x[46] - x[47] - x[60] <= -100)
    m.Equation(-x[48] - x[49] - x[50] - x[51] - x[61] <= -30)
    m.Equation(-x[52] - x[53] - x[54] - x[55] - x[62] <= -25)
    m.Equation(x[28] + x[29] + x[30] + x[31] + x[56] <= 20)
    m.Equation(x[32] + x[33] + x[34] + x[35] + x[57] <= 50)
    m.Equation(x[36] + x[37] + x[38] + x[39] + x[58] <= 47.5)
    m.Equation(x[40] + x[41] + x[42] + x[43] + x[59] <= 28)
    m.Equation(x[44] + x[45] + x[46] + x[47] + x[60] <= 100)
    m.Equation(x[48] + x[49] + x[50] + x[51] + x[61] <= 30)
    m.Equation(x[52] + x[53] + x[54] + x[55] + x[62] <= 25)
    m.Equation(x[0] + x[4] + x[5] + x[6] - 300.5*x[114] <= 0)
    m.Equation(x[1] + x[7] + x[8] + x[9] - 300.5*x[115] <= 0)
    m.Equation(x[2] + x[10] + x[11] + x[12] - 300.5*x[116] <= 0)
    m.Equation(x[3] + x[13] + x[14] + x[15] - 300.5*x[117] <= 0)
    m.Equation(-x[0] - x[1] - x[2] - x[3] - x[56] - x[57] - x[58] - x[59] - x[60] - x[61] - x[62] <= -300.5)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[56] + x[57] + x[58] + x[59] + x[60] + x[61] + x[62] <= 300.5)
    m.Equation(x[7] - x[0] - x[4] - x[5] - x[6] + x[10] + x[13] + x[28] + x[32] + x[36] + x[40] + x[44] + x[48]
        + x[52] == 0)
    m.Equation(x[4] - x[1] - x[7] - x[8] - x[9] + x[11] + x[14] + x[29] + x[33] + x[37] + x[41] + x[45] + x[49]
        + x[53] == 0)
    m.Equation(x[5] - x[2] + x[8] - x[10] - x[11] - x[12] + x[15] + x[30] + x[34] + x[38] + x[42] + x[46] + x[50]
        + x[54] == 0)
    m.Equation(x[6] - x[3] + x[9] + x[12] - x[13] - x[14] - x[15] + x[31] + x[35] + x[39] + x[43] + x[47] + x[51]
        + x[55] == 0)
    m.Equation(x[28] - 0.2*x[63] >= 0)
    m.Equation(x[29] - 0.2*x[64] >= 0)
    m.Equation(x[30] - 0.2*x[65] >= 0)
    m.Equation(x[31] - 0.2*x[66] >= 0)
    m.Equation(x[32] - 0.2*x[67] >= 0)
    m.Equation(x[33] - 0.2*x[68] >= 0)
    m.Equation(x[34] - 0.2*x[69] >= 0)
    m.Equation(x[35] - 0.2*x[70] >= 0)
    m.Equation(x[36] - 0.2*x[71] >= 0)
    m.Equation(x[37] - 0.2*x[72] >= 0)
    m.Equation(x[38] - 0.2*x[73] >= 0)
    m.Equation(x[39] - 0.2*x[74] >= 0)
    m.Equation(x[40] - 0.2*x[75] >= 0)
    m.Equation(x[41] - 0.2*x[76] >= 0)
    m.Equation(x[42] - 0.2*x[77] >= 0)
    m.Equation(x[43] - 0.2*x[78] >= 0)
    m.Equation(x[44] - 0.2*x[79] >= 0)
    m.Equation(x[45] - 0.2*x[80] >= 0)
    m.Equation(x[46] - 0.2*x[81] >= 0)
    m.Equation(x[47] - 0.2*x[82] >= 0)
    m.Equation(x[48] - 0.2*x[83] >= 0)
    m.Equation(x[49] - 0.2*x[84] >= 0)
    m.Equation(x[50] - 0.2*x[85] >= 0)
    m.Equation(x[51] - 0.2*x[86] >= 0)
    m.Equation(x[52] - 0.2*x[87] >= 0)
    m.Equation(x[53] - 0.2*x[88] >= 0)
    m.Equation(x[54] - 0.2*x[89] >= 0)
    m.Equation(x[55] - 0.2*x[90] >= 0)
    m.Equation(x[28] - 20*x[63] <= 0)
    m.Equation(x[29] - 20*x[64] <= 0)
    m.Equation(x[30] - 20*x[65] <= 0)
    m.Equation(x[31] - 20*x[66] <= 0)
    m.Equation(x[32] - 50*x[67] <= 0)
    m.Equation(x[33] - 50*x[68] <= 0)
    m.Equation(x[34] - 50*x[69] <= 0)
    m.Equation(x[35] - 50*x[70] <= 0)
    m.Equation(x[36] - 47.5*x[71] <= 0)
    m.Equation(x[37] - 47.5*x[72] <= 0)
    m.Equation(x[38] - 47.5*x[73] <= 0)
    m.Equation(x[39] - 47.5*x[74] <= 0)
    m.Equation(x[40] - 28*x[75] <= 0)
    m.Equation(x[41] - 28*x[76] <= 0)
    m.Equation(x[42] - 28*x[77] <= 0)
    m.Equation(x[43] - 28*x[78] <= 0)
    m.Equation(x[44] - 100*x[79] <= 0)
    m.Equation(x[45] - 100*x[80] <= 0)
    m.Equation(x[46] - 100*x[81] <= 0)
    m.Equation(x[47] - 100*x[82] <= 0)
    m.Equation(x[48] - 30*x[83] <= 0)
    m.Equation(x[49] - 30*x[84] <= 0)
    m.Equation(x[50] - 30*x[85] <= 0)
    m.Equation(x[51] - 30*x[86] <= 0)
    m.Equation(x[52] - 25*x[87] <= 0)
    m.Equation(x[53] - 25*x[88] <= 0)
    m.Equation(x[54] - 25*x[89] <= 0)
    m.Equation(x[55] - 25*x[90] <= 0)
    m.Equation(x[0] - 0.2*x[91] >= 0)
    m.Equation(x[1] - 0.2*x[92] >= 0)
    m.Equation(x[2] - 0.2*x[93] >= 0)
    m.Equation(x[3] - 0.2*x[94] >= 0)
    m.Equation(x[0] - 300.5*x[91] <= 0)
    m.Equation(x[1] - 300.5*x[92] <= 0)
    m.Equation(x[2] - 300.5*x[93] <= 0)
    m.Equation(x[3] - 300.5*x[94] <= 0)
    m.Equation(x[56] - 0.2*x[107] >= 0)
    m.Equation(x[57] - 0.2*x[108] >= 0)
    m.Equation(x[58] - 0.2*x[109] >= 0)
    m.Equation(x[59] - 0.2*x[110] >= 0)
    m.Equation(x[60] - 0.2*x[111] >= 0)
    m.Equation(x[61] - 0.2*x[112] >= 0)
    m.Equation(x[62] - 0.2*x[113] >= 0)
    m.Equation(x[56] - 20*x[107] <= 0)
    m.Equation(x[57] - 50*x[108] <= 0)
    m.Equation(x[58] - 47.5*x[109] <= 0)
    m.Equation(x[59] - 28*x[110] <= 0)
    m.Equation(x[60] - 100*x[111] <= 0)
    m.Equation(x[61] - 30*x[112] <= 0)
    m.Equation(x[62] - 25*x[113] <= 0)
    m.Equation(x[7] - 0.2*x[98] >= 0)
    m.Equation(x[10] - 0.2*x[101] >= 0)
    m.Equation(x[13] - 0.2*x[104] >= 0)
    m.Equation(x[4] - 0.2*x[95] >= 0)
    m.Equation(x[11] - 0.2*x[102] >= 0)
    m.Equation(x[14] - 0.2*x[105] >= 0)
    m.Equation(x[5] - 0.2*x[96] >= 0)
    m.Equation(x[8] - 0.2*x[99] >= 0)
    m.Equation(x[15] - 0.2*x[106] >= 0)
    m.Equation(x[6] - 0.2*x[97] >= 0)
    m.Equation(x[9] - 0.2*x[100] >= 0)
    m.Equation(x[12] - 0.2*x[103] >= 0)
    m.Equation(x[7] - 300.5*x[98] <= 0)
    m.Equation(x[10] - 300.5*x[101] <= 0)
    m.Equation(x[13] - 300.5*x[104] <= 0)
    m.Equation(x[4] - 300.5*x[95] <= 0)
    m.Equation(x[11] - 300.5*x[102] <= 0)
    m.Equation(x[14] - 300.5*x[105] <= 0)
    m.Equation(x[5] - 300.5*x[96] <= 0)
    m.Equation(x[8] - 300.5*x[99] <= 0)
    m.Equation(x[15] - 300.5*x[106] <= 0)
    m.Equation(x[6] - 300.5*x[97] <= 0)
    m.Equation(x[9] - 300.5*x[100] <= 0)
    m.Equation(x[12] - 300.5*x[103] <= 0)
    t0 = m.Intermediate(1177.97083333333*x[0] + 2975.27555555556*x[1] + 1263.05111111111*x[2] + 1293.07944444444*x[3]
        + 1182.97555555556*x[4] + 1313.09833333333*x[5] + 1293.07944444444*x[6] + 2975.27555555556*x[7]
        + 3025.32277777778*x[8] + 2995.29444444444*x[9] + 1313.09833333333*x[10] + 1233.02277777778*x[11]
        + 1213.00388888889*x[12] + 1293.07944444444*x[13] + 1202.99444444444*x[14]
        + 1213.00388888889*x[15] + 75.0708333333333*x[28] + 150.141666666667*x[29]
        + 280.264444444444*x[30] + 245.231388888889*x[31] + 55.0519444444444*x[32]
        + 125.118055555556*x[33] + 260.245555555556*x[34] + 215.203055555556*x[35]
        + 30.0283333333333*x[36] + 115.108611111111*x[37] + 240.226666666667*x[38]
        + 220.207777777778*x[39] + 55.0519444444444*x[40] + 140.132222222222*x[41]
        + 245.231388888889*x[42] + 245.231388888889*x[43] + 55.0519444444444*x[44]
        + 40.0377777777778*x[45] + 150.141666666667*x[46] + 150.141666666667*x[47]
        + 40.0377777777778*x[48] + 120.113333333333*x[49] + 230.217222222222*x[50]
        + 230.217222222222*x[51] + 30.0283333333333*x[52] + 60.0566666666667*x[53]
        + 175.165277777778*x[54] + 165.155833333333*x[55] + 150.141666666667*x[56] + 135.1275*x[57]
        + 100.094444444444*x[58] + 90.085*x[59] + 40.0377777777778*x[60] + 70.0661111111111*x[61]
        + 45.0425*x[62] + 9345*x[63] + 18690*x[64] + 34888*x[65] + 30527*x[66] + 6853*x[67] + 15575*x[68]
        + 32396*x[69] + 26789*x[70] + 3738*x[71] + 14329*x[72] + 29904*x[73] + 27412*x[74] + 6853*x[75]
        + 17444*x[76] + 30527*x[77] + 30527*x[78] + 6853*x[79] + 4984*x[80] + 18690*x[81] + 18690*x[82]
        + 4984*x[83] + 14952*x[84] + 28658*x[85] + 28658*x[86] + 3738*x[87] + 7476*x[88] + 21805*x[89]
        + 20559*x[90] + 9345*x[91])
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
