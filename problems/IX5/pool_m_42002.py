"""pool_m_42002

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  135 variables (32 integer), 74 equations, 62 slacks
Model:        73 variables, 74 constraints (12 equalities), 302 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -989.913811491, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_m_42002.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=39.796))
    x.append(m.Var(0, lb=0, ub=31.221))
    x.append(m.Var(0, lb=0, ub=30.496))
    x.append(m.Var(0, lb=0, ub=150.465))
    x.append(m.Var(0, lb=0, ub=34.348))
    x.append(m.Var(0, lb=0, ub=22.565))
    x.append(m.Var(0, lb=0, ub=24.319))
    x.append(m.Var(0, lb=0, ub=31.137))
    x.append(m.Var(0, lb=0, ub=38.349))
    x.append(m.Var(3.5119999999999996, lb=2.049, ub=4.975))
    x.append(m.Var(2.634, lb=0.781, ub=4.487))
    x.append(m.Var(3.061, lb=1.223, ub=4.899))
    x.append(m.Var(3.5119999999999996, lb=2.049, ub=4.975))
    x.append(m.Var(2.634, lb=0.781, ub=4.487))
    x.append(m.Var(3.061, lb=1.223, ub=4.899))
    x.append(m.Var(3.5119999999999996, lb=2.049, ub=4.975))
    x.append(m.Var(2.634, lb=0.781, ub=4.487))
    x.append(m.Var(3.061, lb=1.223, ub=4.899))
    x.append(m.Var(0, lb=0, ub=28.411))
    x.append(m.Var(0, lb=0, ub=22.324))
    x.append(m.Var(0, lb=0, ub=31.064))
    x.append(m.Var(0, lb=0, ub=25.968))
    x.append(m.Var(0, lb=0, ub=16.694))
    x.append(m.Var(0, lb=0, ub=31.361))
    x.append(m.Var(0, lb=0, ub=39.568))
    x.append(m.Var(0, lb=0, ub=33.659))
    x.append(m.Var(0, lb=0, ub=21.166))
    x.append(m.Var(0, lb=0, ub=24.417))
    x.append(m.Var(0, lb=0, ub=37.261))
    x.append(m.Var(0, lb=0, ub=38.153))
    x.append(m.Var(0, lb=0, ub=26.055))
    x.append(m.Var(0, lb=0, ub=28.727))
    x.append(m.Var(0, lb=0, ub=34.359))
    x.append(m.Var(0, lb=0, ub=31.399))
    x.append(m.Var(0, lb=0, ub=22.12))
    x.append(m.Var(0, lb=0, ub=19.123))
    x.append(m.Var(0, lb=0, ub=36.25))
    x.append(m.Var(0, lb=0, ub=39.146))
    x.append(m.Var(0, lb=0, ub=41.546))
    x.append(m.Var(0, lb=0, ub=26.5))
    x.append(m.Var(0, lb=0, ub=20.936))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(32)]
    m.Equation(2.049*x[28] + 2.628*x[30] + 4.965*x[33] + 4.975*x[35] + 3.337*x[39] - x[9]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(2.996*x[28] + 1.661*x[30] + 1.939*x[33] + 2.089*x[35] + 4.259*x[39] - x[10]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(1.242*x[28] + 2.321*x[30] + 1.223*x[33] + 1.771*x[35] + 3.887*x[39] - x[11]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(4.065*x[27] + 2.049*x[29] + 2.628*x[31] + 4.965*x[34] + 4.975*x[36] + 2.276*x[38] + 3.337*x[40]
        - x[12]*(x[3] + x[4] + x[5]) == 0)
    m.Equation(0.781*x[27] + 2.996*x[29] + 1.661*x[31] + 1.939*x[34] + 2.089*x[36] + 4.487*x[38] + 4.259*x[40]
        - x[13]*(x[3] + x[4] + x[5]) == 0)
    m.Equation(4.899*x[27] + 1.242*x[29] + 2.321*x[31] + 1.223*x[34] + 1.771*x[36] + 2.685*x[38] + 3.887*x[40]
        - x[14]*(x[3] + x[4] + x[5]) == 0)
    m.Equation(2.628*x[32] + 4.975*x[37] - x[15]*(x[6] + x[7] + x[8]) == 0)
    m.Equation(1.661*x[32] + 2.089*x[37] - x[16]*(x[6] + x[7] + x[8]) == 0)
    m.Equation(2.321*x[32] + 1.771*x[37] - x[17]*(x[6] + x[7] + x[8]) == 0)
    m.Equation(0.6630000000000003*x[18] - 3.402*x[0] - 3.402*x[6] - 1.3530000000000002*x[20]
        + 1.5729999999999995*x[24] + x[9]*x[0] + x[15]*x[6] <= 0)
    m.Equation(0.5659999999999998*x[20] - 2.43*x[0] - 2.43*x[6] - 1.649*x[18] - 0.3410000000000002*x[24] + x[10]*x[0]
        + x[16]*x[6] <= 0)
    m.Equation(3.028*x[18] - 1.871*x[0] - 1.871*x[6] - 0.629*x[20] - 0.10000000000000009*x[24] + x[11]*x[0]
        + x[17]*x[6] <= 0)
    m.Equation(x[9]*x[1] - 3.24*x[1] - 3.24*x[7] + x[15]*x[7] <= 0)
    m.Equation(x[10]*x[1] - 2.453*x[1] - 2.453*x[7] + x[16]*x[7] <= 0)
    m.Equation(x[11]*x[1] - 1.665*x[1] - 1.665*x[7] + x[17]*x[7] <= 0)
    m.Equation(0.04500000000000037*x[26] - 3.292*x[2] - 3.292*x[3] - 1.2429999999999999*x[21] + x[9]*x[2] + x[12]*x[3] <= 0)
    m.Equation(0.3420000000000001*x[21] - 2.654*x[2] - 2.654*x[3] + 1.6050000000000004*x[26] + x[10]*x[2] + x[13]*x[3] <= 0)
    m.Equation(1.5499999999999998*x[26] - 2.337*x[2] - 2.337*x[3] - 1.0950000000000002*x[21] + x[11]*x[2] + x[14]*x[3] <= 0)
    m.Equation(0.8549999999999995*x[23] - 4.11*x[4] - 4.11*x[8] + x[12]*x[4] + x[15]*x[8] <= 0)
    m.Equation(x[13]*x[4] - 2.21*x[4] - 2.21*x[8] - 0.2709999999999999*x[23] + x[16]*x[8] <= 0)
    m.Equation(x[14]*x[4] - 1.824*x[4] - 1.824*x[8] - 0.601*x[23] + x[17]*x[8] <= 0)
    m.Equation(0.8119999999999994*x[25] - 4.163*x[5] - 0.09799999999999986*x[19] - 2.1140000000000003*x[22]
        + x[12]*x[5] <= 0)
    m.Equation(1.349*x[22] - 1.647*x[5] - 0.866*x[19] + 0.44199999999999995*x[25] + x[13]*x[5] <= 0)
    m.Equation(1.2799999999999998*x[19] - 3.619*x[5] - 2.3770000000000002*x[22] - 1.8480000000000003*x[25]
        + x[14]*x[5] <= 0)
    m.Equation(x[27] - 24.417*x[41] <= 0)
    m.Equation(x[28] - 37.261*x[42] <= 0)
    m.Equation(x[29] - 38.153*x[43] <= 0)
    m.Equation(x[30] - 26.055*x[44] <= 0)
    m.Equation(x[31] - 28.727*x[45] <= 0)
    m.Equation(x[32] - 34.359*x[46] <= 0)
    m.Equation(x[33] - 31.399*x[47] <= 0)
    m.Equation(x[34] - 22.12*x[48] <= 0)
    m.Equation(x[35] - 19.123*x[49] <= 0)
    m.Equation(x[36] - 36.25*x[50] <= 0)
    m.Equation(x[37] - 39.146*x[51] <= 0)
    m.Equation(x[38] - 41.546*x[52] <= 0)
    m.Equation(x[39] - 26.5*x[53] <= 0)
    m.Equation(x[40] - 20.936*x[54] <= 0)
    m.Equation(x[0] - 39.796*x[55] <= 0)
    m.Equation(x[1] - 31.221*x[56] <= 0)
    m.Equation(x[2] - 30.496*x[57] <= 0)
    m.Equation(x[3] - 150.465*x[58] <= 0)
    m.Equation(x[4] - 34.348*x[59] <= 0)
    m.Equation(x[5] - 22.565*x[60] <= 0)
    m.Equation(x[6] - 24.319*x[61] <= 0)
    m.Equation(x[7] - 31.137*x[62] <= 0)
    m.Equation(x[8] - 38.349*x[63] <= 0)
    m.Equation(x[18] - 28.411*x[64] <= 0)
    m.Equation(x[19] - 22.324*x[65] <= 0)
    m.Equation(x[20] - 31.064*x[66] <= 0)
    m.Equation(x[21] - 25.968*x[67] <= 0)
    m.Equation(x[22] - 16.694*x[68] <= 0)
    m.Equation(x[23] - 31.361*x[69] <= 0)
    m.Equation(x[24] - 39.568*x[70] <= 0)
    m.Equation(x[25] - 33.659*x[71] <= 0)
    m.Equation(x[26] - 21.166*x[72] <= 0)
    m.Equation(x[18] + x[19] + x[27] <= 23.064)
    m.Equation(x[20] + x[21] + x[22] + x[28] + x[29] <= 60.103)
    m.Equation(x[30] + x[31] + x[32] <= 64.779)
    m.Equation(x[23] + x[33] + x[34] <= 34.866)
    m.Equation(x[24] + x[25] + x[35] + x[36] + x[37] <= 47.285)
    m.Equation(x[38] <= 30.328)
    m.Equation(x[26] + x[39] + x[40] <= 10.001)
    m.Equation(x[0] + x[6] + x[18] + x[20] + x[24] <= 44.352)
    m.Equation(x[1] + x[7] <= 22.218)
    m.Equation(x[2] + x[3] + x[21] + x[26] <= 141.72)
    m.Equation(x[4] + x[8] + x[23] <= 42.791)
    m.Equation(x[5] + x[19] + x[22] + x[25] <= 14.178)
    m.Equation(x[28] - x[0] - x[1] - x[2] + x[30] + x[33] + x[35] + x[39] == 0)
    m.Equation(x[27] - x[3] - x[4] - x[5] + x[29] + x[31] + x[34] + x[36] + x[38] + x[40] == 0)
    m.Equation(x[32] - x[6] - x[7] - x[8] + x[37] == 0)
    m.Equation(x[28] + x[30] + x[33] + x[35] + x[39] <= 72.835)
    m.Equation(x[27] + x[29] + x[31] + x[34] + x[36] + x[38] + x[40] <= 135.802)
    m.Equation(x[32] + x[37] <= 22.112)
    m.Minimize(5.546*x[27] - 11.117*x[0] - 12.665*x[1] - 10.695*x[2] - 10.695*x[3] - 11.722*x[4] - 10.451*x[5]
        - 11.117*x[6] - 12.665*x[7] - 11.722*x[8] - 5.571000000000001*x[18] - 4.905*x[19]
        - 4.1530000000000005*x[20] - 3.731*x[21] - 3.487*x[22] - 5.946*x[23] - 5.896000000000001*x[24]
        - 5.23*x[25] - 6.219*x[26] + 6.964*x[28] + 6.964*x[29] + 6.71*x[30] + 6.71*x[31] + 6.71*x[32]
        + 5.776*x[33] + 5.776*x[34] + 5.221*x[35] + 5.221*x[36] + 5.221*x[37] + 5.096*x[38] + 4.476*x[39]
        + 4.476*x[40] + 16.873*x[41] + 22.567*x[42] + 19.193*x[43] + 14.698*x[44] + 4.364*x[45]
        + 14.909*x[46] + 4.221*x[47] + 17.806*x[48] + 17.378*x[49] + 13.886*x[50] + 16.649*x[51]
        + 14.345*x[52] + 20.366*x[53] + 17.035*x[54] + 7.536*x[55] + 24.879*x[56] + 18.272*x[57]
        + 2.779*x[58] + 18.942*x[59] + 18.226*x[60] + 23.995*x[61] + 12.189*x[62] + 4.634*x[63]
        + 9.732*x[64] + 17.591*x[65] + 8.823*x[66] + 8.956*x[67] + 13.787*x[68] + 5.749*x[69]
        + 8.586*x[70] + 12.592*x[71] + 21.755*x[72])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
