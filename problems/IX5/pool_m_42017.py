"""pool_m_42017

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  150 variables (37 integer), 79 equations, 67 slacks
Model:        83 variables, 79 constraints (12 equalities), 345 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -1170.42900172, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_m_42017.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=32.312))
    x.append(m.Var(0, lb=0, ub=36.508))
    x.append(m.Var(0, lb=0, ub=18.51))
    x.append(m.Var(0, lb=0, ub=32.838))
    x.append(m.Var(0, lb=0, ub=20.131))
    x.append(m.Var(0, lb=0, ub=16.688))
    x.append(m.Var(0, lb=0, ub=40.336))
    x.append(m.Var(0, lb=0, ub=15.928))
    x.append(m.Var(0, lb=0, ub=22.597))
    x.append(m.Var(0, lb=0, ub=31.106))
    x.append(m.Var(0, lb=0, ub=52.854))
    x.append(m.Var(0, lb=0, ub=57.637))
    x.append(m.Var(0, lb=0, ub=36.534))
    x.append(m.Var(2.7600000000000002, lb=0.79, ub=4.73))
    x.append(m.Var(1.8265, lb=0.731, ub=2.922))
    x.append(m.Var(2.2925, lb=1.225, ub=3.36))
    x.append(m.Var(2.7600000000000002, lb=0.79, ub=4.73))
    x.append(m.Var(1.8265, lb=0.731, ub=2.922))
    x.append(m.Var(2.2925, lb=1.225, ub=3.36))
    x.append(m.Var(2.7600000000000002, lb=0.79, ub=4.73))
    x.append(m.Var(1.8265, lb=0.731, ub=2.922))
    x.append(m.Var(2.2925, lb=1.225, ub=3.36))
    x.append(m.Var(0, lb=0, ub=29.322))
    x.append(m.Var(0, lb=0, ub=25.736))
    x.append(m.Var(0, lb=0, ub=34.865))
    x.append(m.Var(0, lb=0, ub=25.038))
    x.append(m.Var(0, lb=0, ub=18.372))
    x.append(m.Var(0, lb=0, ub=21.46))
    x.append(m.Var(0, lb=0, ub=27.991))
    x.append(m.Var(0, lb=0, ub=34.652))
    x.append(m.Var(0, lb=0, ub=25.737))
    x.append(m.Var(0, lb=0, ub=37.783))
    x.append(m.Var(0, lb=0, ub=32.335))
    x.append(m.Var(0, lb=0, ub=39.301))
    x.append(m.Var(0, lb=0, ub=22.247))
    x.append(m.Var(0, lb=0, ub=28.385))
    x.append(m.Var(0, lb=0, ub=19.585))
    x.append(m.Var(0, lb=0, ub=30.641))
    x.append(m.Var(0, lb=0, ub=45.123))
    x.append(m.Var(0, lb=0, ub=38.716))
    x.append(m.Var(0, lb=0, ub=23.093))
    x.append(m.Var(0, lb=0, ub=29.13))
    x.append(m.Var(0, lb=0, ub=36.061))
    x.append(m.Var(0, lb=0, ub=27.326))
    x.append(m.Var(0, lb=0, ub=42.117))
    x.append(m.Var(0, lb=0, ub=39.325))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(37)]
    m.Equation(0.827*x[35] + 4.391*x[38] + 4.73*x[39] + 1.105*x[41] + 3.554*x[43] - x[13]*(x[0] + x[1] + x[2] + x[3]) == 0)
    m.Equation(1.122*x[35] + 2.922*x[38] + 1.853*x[39] + 2.502*x[41] + 1.386*x[43] - x[14]*(x[0] + x[1] + x[2] + x[3]) == 0)
    m.Equation(2.367*x[35] + 1.876*x[38] + 3.36*x[39] + 1.996*x[41] + 1.654*x[43] - x[15]*(x[0] + x[1] + x[2] + x[3]) == 0)
    m.Equation(0.827*x[36] + 3.554*x[44] - x[16]*(x[4] + x[5] + x[6] + x[7] + x[8]) == 0)
    m.Equation(1.122*x[36] + 1.386*x[44] - x[17]*(x[4] + x[5] + x[6] + x[7] + x[8]) == 0)
    m.Equation(2.367*x[36] + 1.654*x[44] - x[18]*(x[4] + x[5] + x[6] + x[7] + x[8]) == 0)
    m.Equation(0.79*x[34] + 0.827*x[37] + 4.73*x[40] + 1.105*x[42] + 2.279*x[45]
        - x[19]*(x[9] + x[10] + x[11] + x[12]) == 0)
    m.Equation(0.731*x[34] + 1.122*x[37] + 1.853*x[40] + 2.502*x[42] + 1.341*x[45]
        - x[20]*(x[9] + x[10] + x[11] + x[12]) == 0)
    m.Equation(1.225*x[34] + 2.367*x[37] + 3.36*x[40] + 1.996*x[42] + 2.873*x[45]
        - x[21]*(x[9] + x[10] + x[11] + x[12]) == 0)
    m.Equation(x[13]*x[0] - 2.203*x[0] - 2.203*x[4] - 1.4129999999999998*x[22] - 1.0979999999999999*x[28] + x[16]*x[4] <= 0)
    m.Equation(0.5659999999999998*x[28] - 1.936*x[0] - 1.936*x[4] - 1.205*x[22] + x[14]*x[0] + x[17]*x[4] <= 0)
    m.Equation(0.07400000000000007*x[28] - 1.922*x[0] - 1.922*x[4] - 0.6969999999999998*x[22] + x[15]*x[0]
        + x[18]*x[4] <= 0)
    m.Equation(1.158*x[31] - 2.396*x[1] - 2.396*x[5] - 2.396*x[9] - 1.6059999999999999*x[23] + x[13]*x[1] + x[16]*x[5]
        + x[19]*x[9] <= 0)
    m.Equation(x[14]*x[1] - 2.046*x[1] - 2.046*x[5] - 2.046*x[9] - 1.315*x[23] - 0.6599999999999999*x[31] + x[17]*x[5]
        + x[20]*x[9] <= 0)
    m.Equation(x[15]*x[1] - 2.304*x[1] - 2.304*x[5] - 2.304*x[9] - 1.0789999999999997*x[23] - 0.6499999999999999*x[31]
        + x[18]*x[5] + x[21]*x[9] <= 0)
    m.Equation(1.5499999999999998*x[32] - 2.004*x[6] - 2.004*x[10] - 1.214*x[24] - 0.899*x[29] + x[16]*x[6]
        + x[19]*x[10] <= 0)
    m.Equation(1.0079999999999998*x[29] - 1.494*x[6] - 1.494*x[10] - 0.763*x[24] - 0.1080000000000001*x[32]
        + x[17]*x[6] + x[20]*x[10] <= 0)
    m.Equation(x[18]*x[6] - 2.098*x[6] - 2.098*x[10] - 0.8729999999999998*x[24] - 0.10199999999999987*x[29]
        - 0.44399999999999995*x[32] + x[21]*x[10] <= 0)
    m.Equation(x[13]*x[2] - 1.997*x[2] - 1.997*x[7] - 1.997*x[11] - 1.207*x[25] - 1.1700000000000002*x[26]
        + x[16]*x[7] + x[19]*x[11] <= 0)
    m.Equation(x[14]*x[2] - 1.797*x[2] - 1.797*x[7] - 1.797*x[11] - 1.0659999999999998*x[25]
        - 0.6749999999999998*x[26] + x[17]*x[7] + x[20]*x[11] <= 0)
    m.Equation(x[15]*x[2] - 2.384*x[2] - 2.384*x[7] - 2.384*x[11] - 1.1589999999999998*x[25]
        - 0.016999999999999904*x[26] + x[18]*x[7] + x[21]*x[11] <= 0)
    m.Equation(1.79*x[27] - 2.601*x[3] - 2.601*x[8] - 2.601*x[12] - 1.496*x[30] + 0.9529999999999998*x[33]
        + x[13]*x[3] + x[16]*x[8] + x[19]*x[12] <= 0)
    m.Equation(1.0690000000000002*x[27] - 1.853*x[3] - 1.853*x[8] - 1.853*x[12] + 0.6489999999999998*x[30]
        - 0.4670000000000001*x[33] + x[14]*x[3] + x[17]*x[8] + x[20]*x[12] <= 0)
    m.Equation(0.06699999999999995*x[27] - 1.809*x[3] - 1.809*x[8] - 1.809*x[12] + 0.18700000000000006*x[30]
        - 0.15500000000000003*x[33] + x[15]*x[3] + x[18]*x[8] + x[21]*x[12] <= 0)
    m.Equation(x[34] - 22.247*x[46] <= 0)
    m.Equation(x[35] - 28.385*x[47] <= 0)
    m.Equation(x[36] - 19.585*x[48] <= 0)
    m.Equation(x[37] - 30.641*x[49] <= 0)
    m.Equation(x[38] - 45.123*x[50] <= 0)
    m.Equation(x[39] - 38.716*x[51] <= 0)
    m.Equation(x[40] - 23.093*x[52] <= 0)
    m.Equation(x[41] - 29.13*x[53] <= 0)
    m.Equation(x[42] - 36.061*x[54] <= 0)
    m.Equation(x[43] - 27.326*x[55] <= 0)
    m.Equation(x[44] - 42.117*x[56] <= 0)
    m.Equation(x[45] - 39.325*x[57] <= 0)
    m.Equation(x[0] - 32.312*x[58] <= 0)
    m.Equation(x[1] - 36.508*x[59] <= 0)
    m.Equation(x[2] - 18.51*x[60] <= 0)
    m.Equation(x[3] - 32.838*x[61] <= 0)
    m.Equation(x[4] - 20.131*x[62] <= 0)
    m.Equation(x[5] - 16.688*x[63] <= 0)
    m.Equation(x[6] - 40.336*x[64] <= 0)
    m.Equation(x[7] - 15.928*x[65] <= 0)
    m.Equation(x[8] - 22.597*x[66] <= 0)
    m.Equation(x[9] - 31.106*x[67] <= 0)
    m.Equation(x[10] - 52.854*x[68] <= 0)
    m.Equation(x[11] - 57.637*x[69] <= 0)
    m.Equation(x[12] - 36.534*x[70] <= 0)
    m.Equation(x[22] - 29.322*x[71] <= 0)
    m.Equation(x[23] - 25.736*x[72] <= 0)
    m.Equation(x[24] - 34.865*x[73] <= 0)
    m.Equation(x[25] - 25.038*x[74] <= 0)
    m.Equation(x[26] - 18.372*x[75] <= 0)
    m.Equation(x[27] - 21.46*x[76] <= 0)
    m.Equation(x[28] - 27.991*x[77] <= 0)
    m.Equation(x[29] - 34.652*x[78] <= 0)
    m.Equation(x[30] - 25.737*x[79] <= 0)
    m.Equation(x[31] - 37.783*x[80] <= 0)
    m.Equation(x[32] - 32.335*x[81] <= 0)
    m.Equation(x[33] - 39.301*x[82] <= 0)
    m.Equation(x[22] + x[23] + x[24] + x[25] + x[34] <= 52.165)
    m.Equation(x[26] + x[35] + x[36] + x[37] <= 58.924)
    m.Equation(x[27] + x[38] <= 36.619)
    m.Equation(x[39] + x[40] <= 17.375)
    m.Equation(x[28] + x[29] + x[30] + x[41] + x[42] <= 67.873)
    m.Equation(x[31] + x[32] + x[33] + x[43] + x[44] <= 43.408)
    m.Equation(x[45] <= 32.931)
    m.Equation(x[0] + x[4] + x[22] + x[28] <= 63.693)
    m.Equation(x[1] + x[5] + x[9] + x[23] + x[31] <= 50.615)
    m.Equation(x[6] + x[10] + x[24] + x[29] + x[32] <= 71.595)
    m.Equation(x[2] + x[7] + x[11] + x[25] + x[26] <= 80.447)
    m.Equation(x[3] + x[8] + x[12] + x[27] + x[30] + x[33] <= 19.617)
    m.Equation(x[35] - x[0] - x[1] - x[2] - x[3] + x[38] + x[39] + x[41] + x[43] == 0)
    m.Equation(x[36] - x[4] - x[5] - x[6] - x[7] - x[8] + x[44] == 0)
    m.Equation(x[34] - x[9] - x[10] - x[11] - x[12] + x[37] + x[40] + x[42] + x[45] == 0)
    m.Equation(x[35] + x[38] + x[39] + x[41] + x[43] <= 53.327)
    m.Equation(x[36] + x[44] <= 41.295)
    m.Equation(x[34] + x[37] + x[40] + x[42] + x[45] <= 136.253)
    m.Minimize(8.995*x[34] - 12.177*x[0] - 12.863*x[1] - 13.108*x[2] - 13.237*x[3] - 12.177*x[4] - 12.863*x[5]
        - 13.611*x[6] - 13.108*x[7] - 13.237*x[8] - 12.863*x[9] - 13.611*x[10] - 13.108*x[11]
        - 13.237*x[12] - 3.1820000000000004*x[22] - 3.8680000000000003*x[23] - 4.616000000000001*x[24]
        - 4.113000000000001*x[25] - 4.918000000000001*x[26] - 7.43*x[27] - 4.199*x[28]
        - 5.633000000000001*x[29] - 5.259*x[30] - 6.074999999999999*x[31] - 6.823*x[32] - 6.449*x[33]
        + 8.19*x[35] + 8.19*x[36] + 8.19*x[37] + 5.807*x[38] + 5.245*x[39] + 5.245*x[40] + 7.978*x[41]
        + 7.978*x[42] + 6.788*x[43] + 6.788*x[44] + 6.85*x[45] + 21.918*x[46] + 5.216*x[47] + 3.181*x[48]
        + 16.548*x[49] + 3.631*x[50] + 21.832*x[51] + 14.077*x[52] + 17.673*x[53] + 15.81*x[54]
        + 11.309*x[55] + 18.462*x[56] + 3.375*x[57] + 10.009*x[58] + 15.188*x[59] + 4.586*x[60]
        + 16.59*x[61] + 7.868*x[62] + 14.084*x[63] + 17.325*x[64] + 8.278*x[65] + 17.467*x[66]
        + 9.72*x[67] + 2.626*x[68] + 19.829*x[69] + 5.978*x[70] + 22.067*x[71] + 17.651*x[72]
        + 9.425*x[73] + 10.425*x[74] + 12.142*x[75] + 5.842*x[76] + 5.697*x[77] + 18.665*x[78]
        + 13.371*x[79] + 8.352*x[80] + 16.929*x[81] + 6.683*x[82])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
