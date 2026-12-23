"""issue-3171

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  159 variables (49 integer), 85 equations, 60 slacks
Model:        99 variables, 85 constraints (25 equalities), 399 linear or quadratic nonzeros
Features:     mixed binary
Reference:    42215.5250005, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       issue-3171.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=24.427))
    x.append(m.Var(0, lb=0, ub=25.144))
    x.append(m.Var(0, lb=0, ub=32.774))
    x.append(m.Var(0, lb=0, ub=26.387))
    x.append(m.Var(0, lb=0, ub=31.815))
    x.append(m.Var(0, lb=0, ub=24.663))
    x.append(m.Var(0, lb=0, ub=27.287))
    x.append(m.Var(0, lb=0, ub=29.904))
    x.append(m.Var(0, lb=0, ub=32.373))
    x.append(m.Var(0, lb=0, ub=31.451))
    x.append(m.Var(0, lb=0, ub=36.908))
    x.append(m.Var(0, lb=0, ub=36.049))
    x.append(m.Var(0, lb=0, ub=33.756))
    x.append(m.Var(0, lb=0, ub=28.947))
    x.append(m.Var(0, lb=0, ub=25.081))
    x.append(m.Var(0, lb=0, ub=24.578))
    x.append(m.Var(0, lb=0, ub=33.569))
    x.append(m.Var(0, lb=0, ub=37.122))
    x.append(m.Var(0, lb=0, ub=33.444))
    x.append(m.Var(0, lb=0, ub=32.5))
    x.append(m.Var(0, lb=0, ub=24.859))
    x.append(m.Var(0, lb=0, ub=36.419))
    x.append(m.Var(0, lb=0, ub=26.165))
    x.append(m.Var(0, lb=0, ub=28.858))
    x.append(m.Var(0, lb=0, ub=31.107))
    x += [m.Var(0, lb=0, ub=46.762) for _ in range(25)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(49)]
    m.Equation(x[0] - x[25] == 18.26)
    m.Equation(x[0] - 24.427*x[50] + 0.48854*x[87] <= 0)
    m.Equation(x[1] + x[25] - x[26] == 11.602)
    m.Equation(x[1] - 25.144*x[51] + 0.50288*x[77] + 0.50288*x[80] - 0.50288*x[84] - 0.50288*x[86] + 0.50288*x[88]
        + 0.50288*x[89] + 0.50288*x[92] - 0.50288*x[98] <= 0)
    m.Equation(x[1] - 13.432*x[51] + 0.13432*x[77] + 0.13432*x[80] + 0.13432*x[84] - 0.13432*x[86] - 0.13432*x[88]
        - 0.13432*x[89] - 0.13432*x[92] - 0.13432*x[98] >= 0)
    m.Equation(x[2] + x[26] - x[27] == 11.179)
    m.Equation(x[2] - 32.774*x[52] + 0.65548*x[79] - 0.65548*x[92] - 0.65548*x[93] <= 0)
    m.Equation(x[2] - 21.371*x[52] - 0.21371*x[79] + 0.21371*x[92] - 0.21371*x[93] >= 0)
    m.Equation(x[3] + x[27] - x[28] == 31.454)
    m.Equation(x[3] - 26.387*x[53] - 0.52774*x[80] <= 0)
    m.Equation(x[3] - 11.027*x[53] - 0.11027*x[80] >= 0)
    m.Equation(x[4] + x[28] - x[29] == 21.268)
    m.Equation(x[4] - 31.815*x[54] - 0.6363*x[96] <= 0)
    m.Equation(x[4] - 19.205*x[54] + 0.19205*x[96] >= 0)
    m.Equation(x[5] + x[29] - x[30] == 7.192)
    m.Equation(x[5] - 24.663*x[55] - 0.49326*x[94] <= 0)
    m.Equation(x[5] - 9.582*x[55] + 0.09582*x[94] >= 0)
    m.Equation(x[6] + x[30] - x[31] == 31.521)
    m.Equation(x[6] - 27.287*x[56] + 0.54574*x[75] - 0.54574*x[82] - 0.54574*x[90] + 0.54574*x[95] <= 0)
    m.Equation(x[6] - 5.814*x[56] + 0.05814*x[75] + 0.05814*x[82] + 0.05814*x[90] + 0.05814*x[95] >= 0)
    m.Equation(x[7] + x[31] - x[32] == 26.888)
    m.Equation(x[7] - 29.904*x[57] + 0.59808*x[80] <= 0)
    m.Equation(x[7] - 6.074*x[57] + 0.06074*x[80] >= 0)
    m.Equation(x[8] + x[32] - x[33] == 16.811)
    m.Equation(x[8] - 32.373*x[58] <= 0)
    m.Equation(x[8] - 22.073*x[58] >= 0)
    m.Equation(x[9] + x[33] - x[34] == 10.234)
    m.Equation(x[9] - 31.451*x[59] - 0.62902*x[76] + 0.62902*x[88] <= 0)
    m.Equation(x[9] - 11.765*x[59] + 0.11765*x[76] + 0.11765*x[88] >= 0)
    m.Equation(x[10] + x[34] - x[35] == 34.795)
    m.Equation(x[10] - 36.908*x[60] - 0.73816*x[79] - 0.73816*x[84] - 0.73816*x[93] + 0.73816*x[96] <= 0)
    m.Equation(x[10] - 14.416*x[60] + 0.14416*x[79] - 0.14416*x[84] - 0.14416*x[93] - 0.14416*x[96] >= 0)
    m.Equation(x[11] + x[35] - x[36] == 16.682)
    m.Equation(x[11] - 36.049*x[61] - 0.72098*x[75] <= 0)
    m.Equation(x[11] - 22.875*x[61] - 0.22875*x[75] >= 0)
    m.Equation(x[12] + x[36] - x[37] == 30.901)
    m.Equation(x[12] - 33.756*x[62] + 0.67512*x[82] + 0.67512*x[83] + 0.67512*x[91] + 0.67512*x[95] - 0.67512*x[98] <= 0)
    m.Equation(x[12] - 15.757*x[62] + 0.15757*x[82] - 0.15757*x[83] + 0.15757*x[91] + 0.15757*x[95] - 0.15757*x[98] >= 0)
    m.Equation(x[13] + x[37] - x[38] == 17.787)
    m.Equation(x[13] - 28.947*x[63] - 0.57894*x[78] - 0.57894*x[80] - 0.57894*x[97] + 0.57894*x[98] <= 0)
    m.Equation(x[13] - 6.928*x[63] + 0.06928*x[78] + 0.06928*x[80] - 0.06928*x[97] - 0.06928*x[98] >= 0)
    m.Equation(x[14] + x[38] - x[39] == 38.96)
    m.Equation(x[14] - 25.081*x[64] + 0.50162*x[86] <= 0)
    m.Equation(x[14] - 16.88*x[64] - 0.1688*x[86] >= 0)
    m.Equation(x[15] + x[39] - x[40] == 36.356)
    m.Equation(x[15] - 24.578*x[65] + 0.49156*x[81] - 0.49156*x[90] <= 0)
    m.Equation(x[15] - 13.63*x[65] + 0.1363*x[81] + 0.1363*x[90] >= 0)
    m.Equation(x[16] + x[40] - x[41] == 16.979)
    m.Equation(x[16] - 33.569*x[66] + 0.67138*x[82] - 0.67138*x[83] + 0.67138*x[92] <= 0)
    m.Equation(x[17] + x[41] - x[42] == 32.483)
    m.Equation(x[17] - 37.122*x[67] - 0.74244*x[81] <= 0)
    m.Equation(x[18] + x[42] - x[43] == 37.172)
    m.Equation(x[18] - 33.444*x[68] - 0.66888*x[76] - 0.66888*x[85] - 0.66888*x[90] + 0.66888*x[97] <= 0)
    m.Equation(x[19] + x[43] - x[44] == 15.488)
    m.Equation(x[19] - 32.5*x[69] + 0.65*x[83] + 0.65*x[91] + 0.65*x[93] - 0.65*x[97] <= 0)
    m.Equation(x[20] + x[44] - x[45] == 16.895)
    m.Equation(x[20] - 24.859*x[70] + 0.49718*x[87] + 0.49718*x[92] <= 0)
    m.Equation(x[21] + x[45] - x[46] == 23.992)
    m.Equation(x[21] - 36.419*x[71] - 0.72838*x[79] + 0.72838*x[87] + 0.72838*x[98] <= 0)
    m.Equation(x[22] + x[46] - x[47] == 32.179)
    m.Equation(x[22] - 26.165*x[72] + 0.5233*x[77] - 0.5233*x[85] + 0.5233*x[94] <= 0)
    m.Equation(x[22] - 14.438*x[72] + 0.14438*x[77] - 0.14438*x[85] + 0.14438*x[94] >= 0)
    m.Equation(x[23] + x[47] - x[48] == 25.904)
    m.Equation(x[23] - 28.858*x[73] - 0.57716*x[77] + 0.57716*x[89] - 0.57716*x[93] <= 0)
    m.Equation(x[24] + x[48] - x[49] == 18.585)
    m.Equation(x[24] - 31.107*x[74] - 0.62214*x[78] + 0.62214*x[81] - 0.62214*x[96] <= 0)
    m.Equation(x[75] + x[76] <= 1)
    m.Equation(x[76] + x[77] <= 1)
    m.Equation(x[77] + x[78] <= 1)
    m.Equation(x[78] + x[79] <= 1)
    m.Equation(x[80] + x[81] <= 1)
    m.Equation(x[81] + x[82] <= 1)
    m.Equation(x[82] + x[83] <= 1)
    m.Equation(x[83] + x[84] <= 1)
    m.Equation(x[80] + x[84] <= 1)
    m.Equation(x[85] + x[86] <= 1)
    m.Equation(x[86] + x[87] <= 1)
    m.Equation(x[87] + x[88] <= 1)
    m.Equation(x[88] + x[89] <= 1)
    m.Equation(x[89] + x[90] <= 1)
    m.Equation(x[90] + x[91] <= 1)
    m.Equation(x[85] + x[92] <= 1)
    m.Equation(x[94] + x[95] <= 1)
    m.Equation(x[95] + x[96] <= 1)
    m.Equation(x[97] + x[98] <= 1)
    t0 = m.Intermediate(0.5848*x[0] + 4.0194*x[1] + 4.7162*x[2] + 2.0177*x[3] + 1.9631*x[4] + 0.6887*x[5] + 3.9546*x[6]
        + 3.4019*x[7] + 3.7888*x[8] + 1.6003*x[9] + 2.6173*x[10] + 3.0378*x[11] + 3.451*x[12]
        + 3.7954*x[13] + 2.8486*x[14] + 3.7517*x[15] + 3.2385*x[16] + 1.0732*x[17] + 1.5092*x[18]
        + 1.2789*x[19] + 2.3069*x[20] + 1.1266*x[21] + 4.7435*x[22] + 2.7308*x[23] + 3.3885*x[24]
        + 1.6853*x[25] + 0.4044*x[26] + 1.3623*x[27] + 0.6979*x[28] + 1.5432*x[29] + 1.342*x[30]
        + 1.0642*x[31] + 0.7355*x[32] + 0.9302*x[33] + 0.8402*x[34] + 1.4193*x[35] + 0.5941*x[36]
        + 0.4356*x[37] + 1.9367*x[38] + 0.3266*x[39] + 1.5609*x[40] + 1.9467*x[41] + 1.6249*x[42]
        + 0.8093*x[43] + 1.0846*x[44] + 0.8254*x[45] + 1.0207*x[46] + 1.9059*x[47] + 0.3341*x[48]
        + 1.3017*x[49] + 3287.284*x[50] + 3682.67*x[51] + 1524.613*x[52] + 1961.865*x[53] + 4107.433*x[54]
        + 3449.128*x[55] + 854.136*x[56] + 1551.176*x[57] + 831.014*x[58] + 4824.364*x[59] + 1247.71*x[60]
        + 2716.845*x[61] + 1012.623*x[62] + 4110.066*x[63] + 2884.502*x[64] + 4057.008*x[65]
        + 566.044*x[66] + 3096.366*x[67] + 1795.734*x[68] + 577.118*x[69] + 721.036*x[70] + 3197.163*x[71]
        + 3527.957*x[72] + 3726.333*x[73] + 3527.908*x[74] - 127.009*x[75] - 127.009*x[76] - 127.009*x[77]
        - 127.009*x[78] - 127.009*x[79])
    t1 = m.Intermediate(-(127.009*x[80]) - 127.009*x[81] - 127.009*x[82] - 127.009*x[83] - 127.009*x[84] - 127.009*x[85]
        - 127.009*x[86] - 127.009*x[87] - 127.009*x[88] - 127.009*x[89] - 127.009*x[90] - 127.009*x[91]
        - 127.009*x[92] - 127.009*x[93] - 127.009*x[94] - 127.009*x[95] - 127.009*x[96] - 127.009*x[97]
        - 127.009*x[98])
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
