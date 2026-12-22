"""explin2

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  problem with mixed exponential and linear terms
Type:         NLP, minimize
Solver size:  120 variables (0 integer), 0 equations, 0 slacks
Model:        120 variables, 0 constraints (0 equalities), 120 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: exp
Reference:    -724459.142982, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       explin2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=10) for _ in range(120)]
    t0 = m.Intermediate(-(10*x[0]) - 20*x[1] - 30*x[2] - 40*x[3] - 50*x[4] - 60*x[5] - 70*x[6] - 80*x[7] - 90*x[8] - 100*x[9]
        - 110*x[10] - 120*x[11] - 130*x[12] - 140*x[13] - 150*x[14] - 160*x[15] - 170*x[16] - 180*x[17]
        - 190*x[18] - 200*x[19] - 210*x[20] - 220*x[21] - 230*x[22] - 240*x[23] - 250*x[24] - 260*x[25]
        - 270*x[26] - 280*x[27] - 290*x[28] - 300*x[29] - 310*x[30] - 320*x[31] - 330*x[32] - 340*x[33]
        - 350*x[34] - 360*x[35] - 370*x[36] - 380*x[37] - 390*x[38] - 400*x[39] - 410*x[40] - 420*x[41]
        - 430*x[42] - 440*x[43] - 450*x[44] - 460*x[45] - 470*x[46] - 480*x[47] - 490*x[48] - 500*x[49]
        - 510*x[50] - 520*x[51] - 530*x[52] - 540*x[53] - 550*x[54] - 560*x[55] - 570*x[56] - 580*x[57]
        - 590*x[58] - 600*x[59] - 610*x[60] - 620*x[61] - 630*x[62] - 640*x[63] - 650*x[64] - 660*x[65]
        - 670*x[66] - 680*x[67] - 690*x[68] - 700*x[69] - 710*x[70] - 720*x[71] - 730*x[72] - 740*x[73]
        - 750*x[74] - 760*x[75] - 770*x[76] - 780*x[77] - 790*x[78] - 800*x[79])
    t1 = m.Intermediate(m.exp(0.1*(x[0]*x[1])/10) - 810*x[80] - 820*x[81] - 830*x[82] - 840*x[83] - 850*x[84] - 860*x[85]
        - 870*x[86] - 880*x[87] - 890*x[88] - 900*x[89] - 910*x[90] - 920*x[91] - 930*x[92] - 940*x[93]
        - 950*x[94] - 960*x[95] - 970*x[96] - 980*x[97] - 990*x[98] - 1000*x[99] - 1010*x[100]
        - 1020*x[101] - 1030*x[102] - 1040*x[103] - 1050*x[104] - 1060*x[105] - 1070*x[106] - 1080*x[107]
        - 1090*x[108] - 1100*x[109] - 1110*x[110] - 1120*x[111] - 1130*x[112] - 1140*x[113] - 1150*x[114]
        - 1160*x[115] - 1170*x[116] - 1180*x[117] - 1190*x[118] - 1200*x[119] + m.exp(0.2*(x[1]*x[2])/10)
        + m.exp(0.30000000000000004*(x[2]*x[3])/10) + m.exp(0.4*(x[3]*x[4])/10)
        + m.exp(0.5*(x[4]*x[5])/10) + m.exp(0.6000000000000001*(x[5]*x[6])/10)
        + m.exp(0.7000000000000001*(x[6]*x[7])/10) + m.exp(0.8*(x[7]*x[8])/10) + m.exp(0.9*(x[8]*x[9])/10)
        + m.exp(x[9]*x[10]/10))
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
