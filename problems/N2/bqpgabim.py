"""bqpgabim

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  The first 50 variable subproblem from BQPGAUSS. but with variables 1, 15, 42 and 50 fixed at
              zero
Type:         QP, minimize
Solver size:  50 variables (0 integer), 4 equations, 0 slacks
Model:        50 variables, 4 constraints (4 equalities), 54 linear or quadratic nonzeros
Features:     convex; equality constraints only
Reference:    -3.79175296819e-05, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       bqpgabim.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=-0.1, ub=0.1))
    x.append(m.Var(0, lb=-0.0039206, ub=0.1))
    x.append(m.Var(0, lb=-0.1, ub=0.099999))
    x.append(m.Var(0, lb=-0.10001, ub=0.09999))
    x.append(m.Var(0, lb=-0.1, ub=0.099997))
    x.append(m.Var(0, lb=-0.099994, ub=6.1561e-06))
    x.append(m.Var(0, lb=-0.0039119, ub=0.099986))
    x.append(m.Var(0, lb=-0.10001, ub=0.025683))
    x.append(m.Var(0, lb=-0.099987, ub=0.10001))
    x.append(m.Var(0, lb=-0.099988, ub=0.10001))
    x.append(m.Var(0, lb=-0.10001, ub=0.0028998))
    x.append(m.Var(0, lb=-0.099952, ub=4.7652e-05))
    x.append(m.Var(0, lb=-4.5551e-05, ub=0.099954))
    x.append(m.Var(0, lb=-0.099999, ub=0.1))
    x.append(m.Var(0, lb=-0.1, ub=0.1))
    x.append(m.Var(0, lb=-0.072801, ub=0.1))
    x.append(m.Var(0, lb=-0.1, ub=0.1))
    x.append(m.Var(0, lb=-0.099992, ub=8.3681e-06))
    x.append(m.Var(0, lb=-0.1, ub=0.1))
    x.append(m.Var(0, lb=-0.099956, ub=4.3809e-05))
    x.append(m.Var(0, lb=-0.1, ub=0.1))
    x.append(m.Var(0, lb=-0.099961, ub=3.9248e-05))
    x += [m.Var(0, lb=-0.1, ub=0.1) for _ in range(2)]
    x.append(m.Var(0, lb=-0.004111, ub=0.1))
    x += [m.Var(0, lb=-0.1, ub=0.1) for _ in range(3)]
    x.append(m.Var(0, lb=-0.096988, ub=0.10002))
    x += [m.Var(0, lb=-0.1, ub=0.1) for _ in range(2)]
    x.append(m.Var(0, lb=-0.058439, ub=0.1))
    x.append(m.Var(0, lb=-4.5616e-06, ub=0.099995))
    x.append(m.Var(0, lb=-0.099999, ub=7.3117e-07))
    x.append(m.Var(0, lb=-0.099991, ub=9.3168e-06))
    x.append(m.Var(0, lb=-0.099977, ub=0.10002))
    x.append(m.Var(0, lb=-0.099984, ub=1.5812e-05))
    x.append(m.Var(0, lb=-0.1, ub=0.1))
    x.append(m.Var(0, lb=-3.9611e-06, ub=0.099996))
    x.append(m.Var(0, lb=-8.8262e-06, ub=0.099991))
    x.append(m.Var(0, lb=-0.10001, ub=0.099986))
    x.append(m.Var(0, lb=-0.1, ub=0.1))
    x.append(m.Var(0, lb=-1.9873e-06, ub=0.099998))
    x.append(m.Var(0, lb=-0.1, ub=0.1))
    x.append(m.Var(0, lb=-0.099993, ub=7.422e-06))
    x.append(m.Var(0, lb=-0.099999, ub=8.2308e-07))
    x.append(m.Var(0, lb=-3.0424e-06, ub=0.099997))
    x.append(m.Var(0, lb=-0.099985, ub=1.5119e-05))
    x.append(m.Var(0, lb=-0.10004, ub=0.024305))
    x.append(m.Var(0, lb=-0.1, ub=0.1))
    d0 = m.Intermediate(0.5*(x[0]*x[0]))
    d1 = m.Intermediate(0.5*(x[1]*x[1]))
    d2 = m.Intermediate(0.5*(x[2]*x[2]))
    d3 = m.Intermediate(0.5*(x[3]*x[3]))
    d4 = m.Intermediate(0.5*(x[4]*x[4]))
    d5 = m.Intermediate(0.5*(x[5]*x[5]))
    d6 = m.Intermediate(0.5*(x[6]*x[6]))
    d7 = m.Intermediate(0.5*(x[7]*x[7]))
    d8 = m.Intermediate(0.5*(x[8]*x[8]))
    d9 = m.Intermediate(0.5*(x[9]*x[9]))
    d10 = m.Intermediate(0.5*(x[10]*x[10]))
    d11 = m.Intermediate(0.5*(x[11]*x[11]))
    d12 = m.Intermediate(0.5*(x[12]*x[12]))
    d13 = m.Intermediate(0.5*(x[13]*x[13]))
    d14 = m.Intermediate(0.5*(x[14]*x[14]))
    d15 = m.Intermediate(0.5*(x[15]*x[15]))
    d16 = m.Intermediate(0.5*(x[16]*x[16]))
    d17 = m.Intermediate(0.5*(x[17]*x[17]))
    d18 = m.Intermediate(0.5*(x[18]*x[18]))
    d19 = m.Intermediate(0.5*(x[19]*x[19]))
    d20 = m.Intermediate(0.5*(x[20]*x[20]))
    d21 = m.Intermediate(0.5*(x[21]*x[21]))
    d22 = m.Intermediate(0.5*(x[22]*x[22]))
    d23 = m.Intermediate(0.5*(x[23]*x[23]))
    d24 = m.Intermediate(0.5*(x[24]*x[24]))
    d25 = m.Intermediate(0.5*(x[25]*x[25]))
    d26 = m.Intermediate(0.5*(x[26]*x[26]))
    d27 = m.Intermediate(0.5*(x[27]*x[27]))
    d28 = m.Intermediate(0.5*(x[28]*x[28]))
    d29 = m.Intermediate(0.5*(x[29]*x[29]))
    d30 = m.Intermediate(0.5*(x[30]*x[30]))
    d31 = m.Intermediate(0.5*(x[31]*x[31]))
    d32 = m.Intermediate(0.5*(x[32]*x[32]))
    d33 = m.Intermediate(0.5*(x[33]*x[33]))
    d34 = m.Intermediate(0.5*(x[34]*x[34]))
    d35 = m.Intermediate(0.5*(x[35]*x[35]))
    d36 = m.Intermediate(0.5*(x[36]*x[36]))
    d37 = m.Intermediate(0.5*(x[37]*x[37]))
    d38 = m.Intermediate(0.5*(x[38]*x[38]))
    d39 = m.Intermediate(0.5*(x[39]*x[39]))
    d40 = m.Intermediate(0.5*(x[40]*x[40]))
    d41 = m.Intermediate(0.5*(x[41]*x[41]))
    d42 = m.Intermediate(0.5*(x[42]*x[42]))
    d43 = m.Intermediate(0.5*(x[43]*x[43]))
    d44 = m.Intermediate(0.5*(x[44]*x[44]))
    d45 = m.Intermediate(0.5*(x[45]*x[45]))
    d46 = m.Intermediate(0.5*(x[46]*x[46]))
    d47 = m.Intermediate(0.5*(x[47]*x[47]))
    d48 = m.Intermediate(0.5*(x[48]*x[48]))
    d49 = m.Intermediate(0.5*(x[49]*x[49]))
    d50 = m.Intermediate(x[0]*x[10])
    d51 = m.Intermediate(x[0]*x[11])
    d52 = m.Intermediate(x[0]*x[19])
    d53 = m.Intermediate(x[0]*x[20])
    d54 = m.Intermediate(x[0]*x[28])
    d55 = m.Intermediate(x[0]*x[35])
    d56 = m.Intermediate(x[0]*x[36])
    d57 = m.Intermediate(x[0]*x[40])
    d58 = m.Intermediate(x[0]*x[41])
    d59 = m.Intermediate(x[0]*x[48])
    d60 = m.Intermediate(x[1]*x[10])
    d61 = m.Intermediate(x[1]*x[12])
    d62 = m.Intermediate(x[1]*x[19])
    d63 = m.Intermediate(x[1]*x[21])
    d64 = m.Intermediate(x[1]*x[28])
    d65 = m.Intermediate(x[1]*x[29])
    d66 = m.Intermediate(x[1]*x[35])
    d67 = m.Intermediate(x[1]*x[37])
    d68 = m.Intermediate(x[1]*x[40])
    d69 = m.Intermediate(x[1]*x[48])
    d70 = m.Intermediate(x[2]*x[10])
    d71 = m.Intermediate(x[2]*x[19])
    d72 = m.Intermediate(x[2]*x[22])
    d73 = m.Intermediate(x[2]*x[28])
    d74 = m.Intermediate(x[2]*x[35])
    d75 = m.Intermediate(x[2]*x[40])
    d76 = m.Intermediate(x[2]*x[42])
    d77 = m.Intermediate(x[2]*x[48])
    d78 = m.Intermediate(x[2]*x[49])
    d79 = m.Intermediate(x[3]*x[10])
    d80 = m.Intermediate(x[3]*x[13])
    d81 = m.Intermediate(x[3]*x[19])
    d82 = m.Intermediate(x[3]*x[28])
    d83 = m.Intermediate(x[3]*x[30])
    d84 = m.Intermediate(x[3]*x[35])
    d85 = m.Intermediate(x[3]*x[40])
    d86 = m.Intermediate(x[3]*x[43])
    d87 = m.Intermediate(x[3]*x[48])
    d88 = m.Intermediate(x[4]*x[10])
    d89 = m.Intermediate(x[4]*x[14])
    d90 = m.Intermediate(x[4]*x[19])
    d91 = m.Intermediate(x[4]*x[23])
    d92 = m.Intermediate(x[4]*x[28])
    d93 = m.Intermediate(x[4]*x[31])
    d94 = m.Intermediate(x[4]*x[35])
    d95 = m.Intermediate(x[4]*x[38])
    d96 = m.Intermediate(x[4]*x[40])
    d97 = m.Intermediate(x[4]*x[44])
    d98 = m.Intermediate(x[4]*x[48])
    d99 = m.Intermediate(x[5]*x[10])
    d100 = m.Intermediate(x[5]*x[15])
    d101 = m.Intermediate(x[5]*x[19])
    d102 = m.Intermediate(x[5]*x[24])
    d103 = m.Intermediate(x[5]*x[28])
    d104 = m.Intermediate(x[5]*x[32])
    d105 = m.Intermediate(x[5]*x[35])
    d106 = m.Intermediate(x[5]*x[40])
    d107 = m.Intermediate(x[5]*x[45])
    d108 = m.Intermediate(x[5]*x[48])
    d109 = m.Intermediate(x[6]*x[10])
    d110 = m.Intermediate(x[6]*x[16])
    d111 = m.Intermediate(x[6]*x[19])
    d112 = m.Intermediate(x[6]*x[28])
    d113 = m.Intermediate(x[6]*x[33])
    d114 = m.Intermediate(x[6]*x[35])
    d115 = m.Intermediate(x[6]*x[40])
    d116 = m.Intermediate(x[6]*x[48])
    d117 = m.Intermediate(x[7]*x[10])
    d118 = m.Intermediate(x[7]*x[19])
    d119 = m.Intermediate(x[7]*x[28])
    d120 = m.Intermediate(x[7]*x[35])
    d121 = m.Intermediate(x[7]*x[39])
    d122 = m.Intermediate(x[7]*x[40])
    d123 = m.Intermediate(x[7]*x[48])
    d124 = m.Intermediate(x[8]*x[10])
    d125 = m.Intermediate(x[8]*x[19])
    d126 = m.Intermediate(x[8]*x[25])
    d127 = m.Intermediate(x[8]*x[28])
    d128 = m.Intermediate(x[8]*x[34])
    d129 = m.Intermediate(x[8]*x[35])
    d130 = m.Intermediate(x[8]*x[40])
    d131 = m.Intermediate(x[8]*x[48])
    d132 = m.Intermediate(x[9]*x[10])
    d133 = m.Intermediate(x[9]*x[19])
    d134 = m.Intermediate(x[9]*x[28])
    d135 = m.Intermediate(x[9]*x[35])
    d136 = m.Intermediate(x[9]*x[40])
    d137 = m.Intermediate(x[9]*x[46])
    d138 = m.Intermediate(x[10]*x[11])
    d139 = m.Intermediate(x[10]*x[12])
    d140 = m.Intermediate(x[10]*x[13])
    d141 = m.Intermediate(x[10]*x[14])
    d142 = m.Intermediate(x[10]*x[15])
    d143 = m.Intermediate(x[10]*x[16])
    d144 = m.Intermediate(x[10]*x[17])
    d145 = m.Intermediate(x[10]*x[18])
    d146 = m.Intermediate(x[19]*x[20])
    d147 = m.Intermediate(x[19]*x[21])
    d148 = m.Intermediate(x[19]*x[22])
    d149 = m.Intermediate(x[19]*x[23])
    d150 = m.Intermediate(x[19]*x[24])
    d151 = m.Intermediate(x[19]*x[25])
    d152 = m.Intermediate(x[19]*x[26])
    d153 = m.Intermediate(x[19]*x[27])
    d154 = m.Intermediate(x[28]*x[29])
    d155 = m.Intermediate(x[28]*x[30])
    d156 = m.Intermediate(x[28]*x[31])
    d157 = m.Intermediate(x[28]*x[32])
    d158 = m.Intermediate(x[28]*x[33])
    d159 = m.Intermediate(x[28]*x[34])
    d160 = m.Intermediate(x[35]*x[36])
    d161 = m.Intermediate(x[35]*x[37])
    d162 = m.Intermediate(x[35]*x[38])
    d163 = m.Intermediate(x[35]*x[39])
    d164 = m.Intermediate(x[40]*x[41])
    d165 = m.Intermediate(x[40]*x[42])
    d166 = m.Intermediate(x[40]*x[43])
    d167 = m.Intermediate(x[40]*x[44])
    d168 = m.Intermediate(x[40]*x[45])
    d169 = m.Intermediate(x[40]*x[46])
    d170 = m.Intermediate(x[40]*x[47])
    d171 = m.Intermediate(x[48]*x[49])
    m.Equation(x[0] == 0)
    m.Equation(x[14] == 0)
    m.Equation(x[41] == 0)
    m.Equation(x[49] == 0)
    t0 = m.Intermediate(0.056987*x[0] - 0.0061847*x[1] + 0.0052516*x[2] + 0.011729*x[3] + 0.0049596*x[4] - 0.0049271*x[5]
        + 0.012185*x[6] + 0.013238*x[7] - 0.015134*x[8] - 0.012247*x[9] + 0.023741*x[10] - 0.097666*x[11]
        + 0.098702*x[12] + 0.00078901*x[13] + 0.00051663*x[14] - 0.00017477*x[15] + 0.0011795*x[16]
        - 0.017351*x[17] + 0.0013439*x[18] - 0.056977*x[19] + 0.01004*x[20] - 0.08338*x[21]
        - 0.0037526*x[22] - 0.00094555*x[23] - 0.0049258*x[24] - 0.0013959*x[25] - 0.0043749*x[26]
        - 0.0043677*x[27] - 0.027985*x[28] + 0.0018839*x[29] - 0.001234*x[30] - 0.00068139*x[31]
        - 0.035838*x[32] - 0.034857*x[33] + 0.0028724*x[34] + 0.016625*x[35] + 0.013571*x[36]
        - 0.0072447*x[37] - 0.00046034*x[38] - 0.016225*x[39] + 2.2034e-05*x[40] + 0.058844*x[41]
        + 0.0030725*x[42] + 0.0028227*x[43] - 0.020681*x[44] - 0.0054952*x[45] + 0.00062552*x[46]
        + 0.033782*x[47] - 0.0048584*x[48] - 0.0014371*x[49] - 81.463*d171 - 100*d170 - 29.232*d169
        - 100*d168 - 26.427*d167 - 28.225*d166 - 81.463*d165 + 100*d164 - 97.431*d163 - 26.427*d162
        + 99.608*d161 + 100*d160 + 2.9604*d159 + 99.61*d158 - 100*d157 - 26.427*d156 - 28.225*d155
        + 99.608*d154 - 100*d153 - 100*d152 + 2.9604*d151 - 100*d150 - 26.427*d149 - 81.463*d148
        + 99.608*d147 + 100*d146 - 100*d145 - 100*d144 + 99.61*d143 - 100*d142)
    t1 = m.Intermediate(99.608*d139 - 26.427*d141 - 28.225*d140 + 100*d138 + 75.507*d137 - 22.065*d136 - 19.046*d135
        - 26.379*d134 + 29.241*d133 + 29.135*d132 - 2.9243*d131 + 2.2464*d130 + 1.9168*d129 + 90.3*d128
        + 2.6517*d127 - 100*d126 - 2.9605*d125 - 2.9055*d124 + 95.052*d123 - 73.586*d122 + 65.14*d121
        - 63.446*d120 - 87.973*d119 + 97.417*d118 + 97.157*d117 - 97.188*d116 + 75.199*d115 + 64.89*d114
        + 90.3*d113 + 89.946*d112 - 99.631*d111 - 99.709*d110 - 99.32*d109 + 97.565*d108 + 75.507*d107
        - 75.509*d106 - 65.144*d105 + 90.3*d104 - 90.289*d103 - 100*d102 + 100*d101 - 99.709*d100
        + 99.709*d99 + 25.757*d98 + 75.507*d97 - 19.971*d96 + 65.14*d95 - 17.205*d94 + 90.3*d93
        - 23.863*d92 - 100*d91 + 26.427*d90 - 99.709*d89 + 26.35*d88 + 27.539*d87 + 75.507*d86
        - 21.312*d85 - 18.37*d84 + 90.3*d83 - 25.487*d82 + 28.228*d81 - 99.709*d80 + 28.141*d79
        - 97.566*d78 + 79.48*d77 + 75.507*d76 - 61.506*d75 - 53.119*d74 - 73.536*d73 - 100*d72
        + 81.463*d71 + 81.209*d70 - 97.167*d69 + 75.197*d68 + 65.14*d67 + 64.885*d66 + 90.3*d65
        + 89.945*d64 - 100*d63 - 99.698*d62)
    t2 = m.Intermediate(75.507*d58 - 99.709*d61 - 99.213*d60 - 97.537*d59 + 75.507*d57 + 65.14*d56 + 65.103*d55 + 90.362*d54
        - 100*d53 - 100*d52 - 99.709*d51 - 99.819*d50 + 100*d49 + 783.31*d48 + 100*d47 + 100*d46 + 100*d45
        + 100*d44 + 100*d43 + 100*d42 + 100*d41 + 783.31*d40 + 100*d39 + 100*d38 + 100*d37 + 100*d36
        + 783.31*d35 + 100*d34 + 100*d33 + 100*d32 + 100*d31 + 100*d30 + 100*d29 + 783.31*d28 + 100*d27
        + 100*d26 + 100*d25 + 100*d24 + 100*d23 + 100*d22 + 100*d21 + 100*d20 + 783.31*d19 + 100*d18
        + 100*d17 + 100*d16 + 100*d15 + 100*d14 + 100*d13 + 100*d12 + 100*d11 + 783.31*d10 + 1062.4*d9
        + 1062.4*d8 + 1062.4*d7 + 1062.4*d6 + 1062.4*d5 + 1062.4*d4 + 1062.4*d3 + 1062.4*d2 + 1062.4*d1
        + 1062.4*d0)
    m.Minimize(t0 + t1 + t2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
