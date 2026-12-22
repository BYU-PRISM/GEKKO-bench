"""pool_m_42014

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  141 variables (34 integer), 76 equations, 64 slacks
Model:        77 variables, 76 constraints (12 equalities), 320 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -1041.16249765, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_m_42014.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=37.616))
    x.append(m.Var(0, lb=0, ub=28.145))
    x.append(m.Var(0, lb=0, ub=143.304))
    x.append(m.Var(0, lb=0, ub=99.803))
    x.append(m.Var(0, lb=0, ub=24.981))
    x.append(m.Var(0, lb=0, ub=31.695))
    x.append(m.Var(0, lb=0, ub=32.306))
    x.append(m.Var(0, lb=0, ub=18.768))
    x.append(m.Var(0, lb=0, ub=17.601))
    x.append(m.Var(2.4419999999999997, lb=0.72, ub=4.164))
    x.append(m.Var(2.6295, lb=1.144, ub=4.115))
    x.append(m.Var(2.706, lb=0.711, ub=4.701))
    x.append(m.Var(2.4419999999999997, lb=0.72, ub=4.164))
    x.append(m.Var(2.6295, lb=1.144, ub=4.115))
    x.append(m.Var(2.706, lb=0.711, ub=4.701))
    x.append(m.Var(2.4419999999999997, lb=0.72, ub=4.164))
    x.append(m.Var(2.6295, lb=1.144, ub=4.115))
    x.append(m.Var(2.706, lb=0.711, ub=4.701))
    x.append(m.Var(0, lb=0, ub=33.052))
    x.append(m.Var(0, lb=0, ub=24.535))
    x.append(m.Var(0, lb=0, ub=24.39))
    x.append(m.Var(0, lb=0, ub=25.542))
    x.append(m.Var(0, lb=0, ub=26.662))
    x.append(m.Var(0, lb=0, ub=44.346))
    x.append(m.Var(0, lb=0, ub=35.607))
    x.append(m.Var(0, lb=0, ub=39.901))
    x.append(m.Var(0, lb=0, ub=20.97))
    x.append(m.Var(0, lb=0, ub=38.589))
    x.append(m.Var(0, lb=0, ub=15.281))
    x.append(m.Var(0, lb=0, ub=30.249))
    x.append(m.Var(0, lb=0, ub=37.683))
    x.append(m.Var(0, lb=0, ub=32.771))
    x.append(m.Var(0, lb=0, ub=35.071))
    x.append(m.Var(0, lb=0, ub=29.347))
    x.append(m.Var(0, lb=0, ub=30.049))
    x.append(m.Var(0, lb=0, ub=30.523))
    x.append(m.Var(0, lb=0, ub=36.961))
    x.append(m.Var(0, lb=0, ub=21.089))
    x.append(m.Var(0, lb=0, ub=33.894))
    x.append(m.Var(0, lb=0, ub=22.533))
    x.append(m.Var(0, lb=0, ub=22.993))
    x.append(m.Var(0, lb=0, ub=30.15))
    x.append(m.Var(0, lb=0, ub=34.84))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(34)]
    m.Equation(4.164*x[18] + 3.586*x[21] + 3.403*x[22] + 2.766*x[25] + 2.889*x[27] + 3.202*x[30]
        - x[9]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(1.241*x[18] + 1.144*x[21] + 1.873*x[22] + 3.6*x[25] + 3.458*x[27] + 2.881*x[30]
        - x[10]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(0.711*x[18] + 4.701*x[21] + 1.748*x[22] + 2.385*x[25] + 3.648*x[27] + 1.168*x[30]
        - x[11]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(4.164*x[19] + 3.403*x[23] + 2.889*x[28] + 3.202*x[31] - x[12]*x[3] == 0)
    m.Equation(1.241*x[19] + 1.873*x[23] + 3.458*x[28] + 2.881*x[31] - x[13]*x[3] == 0)
    m.Equation(0.711*x[19] + 1.748*x[23] + 3.648*x[28] + 1.168*x[31] - x[14]*x[3] == 0)
    m.Equation(0.72*x[20] + 3.403*x[24] + 2.766*x[26] + 2.889*x[29] - x[15]*(x[4] + x[5] + x[6] + x[7] + x[8]) == 0)
    m.Equation(4.115*x[20] + 1.873*x[24] + 3.6*x[26] + 3.458*x[29] - x[16]*(x[4] + x[5] + x[6] + x[7] + x[8]) == 0)
    m.Equation(3.234*x[20] + 1.748*x[24] + 2.385*x[26] + 3.648*x[29] - x[17]*(x[4] + x[5] + x[6] + x[7] + x[8]) == 0)
    m.Equation(x[9]*x[0] - 1.82*x[0] - 1.82*x[4] - 1.1*x[33] + x[15]*x[4] <= 0)
    m.Equation(0.40200000000000014*x[33] - 3.713*x[0] - 3.713*x[4] + x[10]*x[0] + x[16]*x[4] <= 0)
    m.Equation(x[11]*x[0] - 3.275*x[0] - 3.275*x[4] - 0.040999999999999925*x[33] + x[17]*x[4] <= 0)
    m.Equation(1.3639999999999999*x[40] - 1.838*x[1] - 1.838*x[5] + x[9]*x[1] + x[15]*x[5] <= 0)
    m.Equation(x[10]*x[1] - 3.49*x[1] - 3.49*x[5] - 0.6090000000000004*x[40] + x[16]*x[5] <= 0)
    m.Equation(x[11]*x[1] - 2.549*x[1] - 2.549*x[5] - 1.381*x[40] + x[17]*x[5] <= 0)
    m.Equation(x[9]*x[2] - 3.466*x[2] - 3.466*x[6] - 0.06300000000000017*x[35] - 0.7000000000000002*x[38]
        - 0.5770000000000004*x[39] - 0.26400000000000023*x[41] + x[15]*x[6] <= 0)
    m.Equation(0.891*x[38] - 2.709*x[2] - 2.709*x[6] - 0.8360000000000001*x[35] + 0.7490000000000001*x[39]
        + 0.1719999999999997*x[41] + x[10]*x[2] + x[16]*x[6] <= 0)
    m.Equation(0.7470000000000003*x[39] - 2.901*x[2] - 2.901*x[6] - 1.1529999999999998*x[35] - 0.516*x[38]
        - 1.7329999999999999*x[41] + x[11]*x[2] + x[17]*x[6] <= 0)
    m.Equation(0.3780000000000001*x[36] - 3.025*x[7] - 2.3049999999999997*x[34] + x[15]*x[7] <= 0)
    m.Equation(1.81*x[34] - 2.305*x[7] - 0.43200000000000016*x[36] + x[16]*x[7] <= 0)
    m.Equation(1.104*x[34] - 2.13*x[7] - 0.3819999999999999*x[36] + x[17]*x[7] <= 0)
    m.Equation(0.5599999999999996*x[32] - 3.604*x[3] - 3.604*x[8] - 0.20100000000000007*x[37]
        - 0.40200000000000014*x[42] + x[12]*x[3] + x[15]*x[8] <= 0)
    m.Equation(0.5949999999999998*x[42] - 2.286*x[3] - 2.286*x[8] - 1.045*x[32] - 0.41300000000000003*x[37]
        + x[13]*x[3] + x[16]*x[8] <= 0)
    m.Equation(0.018000000000000016*x[37] - 1.73*x[3] - 1.73*x[8] - 1.0190000000000001*x[32] - 0.562*x[42]
        + x[14]*x[3] + x[17]*x[8] <= 0)
    m.Equation(x[18] - 33.052*x[43] <= 0)
    m.Equation(x[19] - 24.535*x[44] <= 0)
    m.Equation(x[20] - 24.39*x[45] <= 0)
    m.Equation(x[21] - 25.542*x[46] <= 0)
    m.Equation(x[22] - 26.662*x[47] <= 0)
    m.Equation(x[23] - 44.346*x[48] <= 0)
    m.Equation(x[24] - 35.607*x[49] <= 0)
    m.Equation(x[25] - 39.901*x[50] <= 0)
    m.Equation(x[26] - 20.97*x[51] <= 0)
    m.Equation(x[27] - 38.589*x[52] <= 0)
    m.Equation(x[28] - 15.281*x[53] <= 0)
    m.Equation(x[29] - 30.249*x[54] <= 0)
    m.Equation(x[30] - 37.683*x[55] <= 0)
    m.Equation(x[31] - 32.771*x[56] <= 0)
    m.Equation(x[0] - 37.616*x[57] <= 0)
    m.Equation(x[1] - 28.145*x[58] <= 0)
    m.Equation(x[2] - 143.304*x[59] <= 0)
    m.Equation(x[3] - 99.803*x[60] <= 0)
    m.Equation(x[4] - 24.981*x[61] <= 0)
    m.Equation(x[5] - 31.695*x[62] <= 0)
    m.Equation(x[6] - 32.306*x[63] <= 0)
    m.Equation(x[7] - 18.768*x[64] <= 0)
    m.Equation(x[8] - 17.601*x[65] <= 0)
    m.Equation(x[32] - 35.071*x[66] <= 0)
    m.Equation(x[33] - 29.347*x[67] <= 0)
    m.Equation(x[34] - 30.049*x[68] <= 0)
    m.Equation(x[35] - 30.523*x[69] <= 0)
    m.Equation(x[36] - 36.961*x[70] <= 0)
    m.Equation(x[37] - 21.089*x[71] <= 0)
    m.Equation(x[38] - 33.894*x[72] <= 0)
    m.Equation(x[39] - 22.533*x[73] <= 0)
    m.Equation(x[40] - 22.993*x[74] <= 0)
    m.Equation(x[41] - 30.15*x[75] <= 0)
    m.Equation(x[42] - 34.84*x[76] <= 0)
    m.Equation(x[18] + x[19] + x[32] <= 45.229)
    m.Equation(x[20] + x[33] + x[34] <= 33.207)
    m.Equation(x[21] <= 18.725)
    m.Equation(x[22] + x[23] + x[24] + x[35] + x[36] + x[37] <= 57.175)
    m.Equation(x[25] + x[26] + x[38] <= 26.537)
    m.Equation(x[27] + x[28] + x[29] + x[39] <= 34.27)
    m.Equation(x[30] + x[31] + x[40] + x[41] + x[42] <= 36.444)
    m.Equation(x[0] + x[4] + x[33] <= 10.001)
    m.Equation(x[1] + x[5] + x[40] <= 20.121)
    m.Equation(x[2] + x[6] + x[35] + x[38] + x[39] + x[41] <= 116.423)
    m.Equation(x[7] + x[34] + x[36] <= 25.676)
    m.Equation(x[3] + x[8] + x[32] + x[37] + x[42] <= 83.236)
    m.Equation(x[18] - x[0] - x[1] - x[2] + x[21] + x[22] + x[25] + x[27] + x[30] == 0)
    m.Equation(x[19] - x[3] + x[23] + x[28] + x[31] == 0)
    m.Equation(x[20] - x[4] - x[5] - x[6] - x[7] - x[8] + x[24] + x[26] + x[29] == 0)
    m.Equation(x[18] + x[21] + x[22] + x[25] + x[27] + x[30] <= 89.734)
    m.Equation(x[19] + x[23] + x[28] + x[31] <= 73.884)
    m.Equation(x[20] + x[24] + x[26] + x[29] <= 29.787)
    m.Minimize(7.358*x[18] - 10.852*x[0] - 11.918*x[1] - 11.185*x[2] - 11.789*x[3] - 10.852*x[4] - 11.918*x[5]
        - 11.185*x[6] - 11.545*x[7] - 11.789*x[8] + 7.358*x[19] + 6.6*x[20] + 5.584*x[21] + 6.981*x[22]
        + 6.981*x[23] + 6.981*x[24] + 5.773*x[25] + 5.773*x[26] + 4.682*x[27] + 4.682*x[28] + 4.682*x[29]
        + 6.149*x[30] + 6.149*x[31] - 4.431*x[32] - 4.252000000000001*x[33] - 4.945*x[34]
        - 4.204000000000001*x[35] - 4.564*x[36] - 4.808*x[37] - 5.412000000000001*x[38] - 6.503*x[39]
        - 5.768999999999999*x[40] - 5.0360000000000005*x[41] - 5.64*x[42] + 14.397*x[43] + 16.597*x[44]
        + 7.527*x[45] + 9.768*x[46] + 5.926*x[47] + 22.156*x[48] + 9.693*x[49] + 14.017*x[50]
        + 3.222*x[51] + 3.991*x[52] + 3.773*x[53] + 18.692*x[54] + 23.949*x[55] + 3.489*x[56]
        + 10.842*x[57] + 15.048*x[58] + 20.167*x[59] + 13.916*x[60] + 20.186*x[61] + 10.231*x[62]
        + 24.266*x[63] + 15.385*x[64] + 19.262*x[65] + 24.287*x[66] + 2.012*x[67] + 12.31*x[68]
        + 13.239*x[69] + 7.566*x[70] + 2.288*x[71] + 22.426*x[72] + 7.689*x[73] + 16.267*x[74]
        + 8.959*x[75] + 14.85*x[76])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
