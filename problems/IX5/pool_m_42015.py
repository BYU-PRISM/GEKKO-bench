"""pool_m_42015

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  142 variables (37 integer), 71 equations, 62 slacks
Model:        80 variables, 71 constraints (9 equalities), 312 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -1503.82381989, best known (SCIP on the source file)
Checked:      model equals the source; not solved in the time limit
Source:       pool_m_42015.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=29.639))
    x.append(m.Var(0, lb=0, ub=125.387))
    x.append(m.Var(0, lb=0, ub=91.91))
    x.append(m.Var(0, lb=0, ub=38.934))
    x.append(m.Var(0, lb=0, ub=36.482))
    x.append(m.Var(0, lb=0, ub=24.299))
    x.append(m.Var(0, lb=0, ub=22.948))
    x.append(m.Var(0, lb=0, ub=16.095))
    x.append(m.Var(0, lb=0, ub=26.058))
    x.append(m.Var(3.0500000000000003, lb=1.123, ub=4.977))
    x.append(m.Var(2.4859999999999998, lb=0.606, ub=4.366))
    x.append(m.Var(3.0500000000000003, lb=1.123, ub=4.977))
    x.append(m.Var(2.4859999999999998, lb=0.606, ub=4.366))
    x.append(m.Var(3.0500000000000003, lb=1.123, ub=4.977))
    x.append(m.Var(2.4859999999999998, lb=0.606, ub=4.366))
    x.append(m.Var(0, lb=0, ub=35.351))
    x.append(m.Var(0, lb=0, ub=45.931))
    x.append(m.Var(0, lb=0, ub=26.989))
    x.append(m.Var(0, lb=0, ub=34.097))
    x.append(m.Var(0, lb=0, ub=39.886))
    x.append(m.Var(0, lb=0, ub=33.055))
    x.append(m.Var(0, lb=0, ub=37.467))
    x.append(m.Var(0, lb=0, ub=37.046))
    x.append(m.Var(0, lb=0, ub=35.757))
    x.append(m.Var(0, lb=0, ub=36.619))
    x.append(m.Var(0, lb=0, ub=39.061))
    x.append(m.Var(0, lb=0, ub=35.598))
    x.append(m.Var(0, lb=0, ub=27.71))
    x.append(m.Var(0, lb=0, ub=24.215))
    x.append(m.Var(0, lb=0, ub=48.954))
    x.append(m.Var(0, lb=0, ub=37.364))
    x.append(m.Var(0, lb=0, ub=29.053))
    x.append(m.Var(0, lb=0, ub=20.432))
    x.append(m.Var(0, lb=0, ub=24.628))
    x.append(m.Var(0, lb=0, ub=21.984))
    x.append(m.Var(0, lb=0, ub=19.157))
    x.append(m.Var(0, lb=0, ub=27.693))
    x.append(m.Var(0, lb=0, ub=16.595))
    x.append(m.Var(0, lb=0, ub=16.138))
    x.append(m.Var(0, lb=0, ub=15.438))
    x.append(m.Var(0, lb=0, ub=24.967))
    x.append(m.Var(0, lb=0, ub=21.954))
    x.append(m.Var(0, lb=0, ub=18.332))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(37)]
    m.Equation(2.75*x[15] + 3.928*x[19] + 3.328*x[21] + 1.93*x[24] + 1.123*x[26] - x[9]*(x[0] + x[1]) == 0)
    m.Equation(3.671*x[15] + 4.302*x[19] + 0.606*x[21] + 4.366*x[24] + 4.07*x[26] - x[10]*(x[0] + x[1]) == 0)
    m.Equation(2.75*x[16] + 1.768*x[18] + 3.928*x[20] + 3.328*x[22] + 1.93*x[25] + 1.123*x[27] + 4.977*x[29]
        - x[11]*(x[2] + x[3] + x[4]) == 0)
    m.Equation(3.671*x[16] + 3.919*x[18] + 4.302*x[20] + 0.606*x[22] + 4.366*x[25] + 4.07*x[27] + 4.276*x[29]
        - x[12]*(x[2] + x[3] + x[4]) == 0)
    m.Equation(2.75*x[17] + 3.328*x[23] + 1.123*x[28] + 4.977*x[30] - x[13]*(x[5] + x[6] + x[7] + x[8]) == 0)
    m.Equation(3.671*x[17] + 0.606*x[23] + 4.07*x[28] + 4.276*x[30] - x[14]*(x[5] + x[6] + x[7] + x[8]) == 0)
    m.Equation(0.5470000000000002*x[31] - 2.203*x[0] - 2.203*x[5] - 0.43499999999999983*x[32]
        - 0.2729999999999999*x[37] + 2.7740000000000005*x[40] + x[9]*x[0] + x[13]*x[5] <= 0)
    m.Equation(0.129*x[32] - 3.79*x[0] - 3.79*x[5] - 0.11900000000000022*x[31] + 0.5759999999999996*x[37]
        + 0.48599999999999977*x[40] + x[10]*x[0] + x[14]*x[5] <= 0)
    m.Equation(0.9769999999999999*x[34] - 2.951*x[1] - 2.951*x[2] - 1.828*x[38] + x[9]*x[1] + x[11]*x[2] <= 0)
    m.Equation(0.09199999999999964*x[34] - 4.21*x[1] - 4.21*x[2] - 0.13999999999999968*x[38] + x[10]*x[1] + x[12]*x[2] <= 0)
    m.Equation(1.1059999999999999*x[35] - 2.822*x[3] - 2.822*x[6] - 1.054*x[33] + x[11]*x[3] + x[13]*x[6] <= 0)
    m.Equation(x[12]*x[3] - 4.395*x[3] - 4.395*x[6] - 0.47599999999999953*x[33] - 0.09299999999999997*x[35]
        + x[14]*x[6] <= 0)
    m.Equation(1.1270000000000002*x[41] - 3.85*x[7] - 0.5220000000000002*x[36] - 2.7270000000000003*x[39] + x[13]*x[7] <= 0)
    m.Equation(1.201*x[39] - 2.869*x[7] - 2.2630000000000003*x[36] + 1.4069999999999996*x[41] + x[14]*x[7] <= 0)
    m.Equation(2.6380000000000003*x[42] - 2.339*x[4] - 2.339*x[8] + x[11]*x[4] + x[13]*x[8] <= 0)
    m.Equation(0.6819999999999999*x[42] - 3.594*x[4] - 3.594*x[8] + x[12]*x[4] + x[14]*x[8] <= 0)
    m.Equation(x[15] - 35.351*x[43] <= 0)
    m.Equation(x[16] - 45.931*x[44] <= 0)
    m.Equation(x[17] - 26.989*x[45] <= 0)
    m.Equation(x[18] - 34.097*x[46] <= 0)
    m.Equation(x[19] - 39.886*x[47] <= 0)
    m.Equation(x[20] - 33.055*x[48] <= 0)
    m.Equation(x[21] - 37.467*x[49] <= 0)
    m.Equation(x[22] - 37.046*x[50] <= 0)
    m.Equation(x[23] - 35.757*x[51] <= 0)
    m.Equation(x[24] - 36.619*x[52] <= 0)
    m.Equation(x[25] - 39.061*x[53] <= 0)
    m.Equation(x[26] - 35.598*x[54] <= 0)
    m.Equation(x[27] - 27.71*x[55] <= 0)
    m.Equation(x[28] - 24.215*x[56] <= 0)
    m.Equation(x[29] - 48.954*x[57] <= 0)
    m.Equation(x[30] - 37.364*x[58] <= 0)
    m.Equation(x[0] - 29.639*x[59] <= 0)
    m.Equation(x[1] - 125.387*x[60] <= 0)
    m.Equation(x[2] - 91.91*x[61] <= 0)
    m.Equation(x[3] - 38.934*x[62] <= 0)
    m.Equation(x[4] - 36.482*x[63] <= 0)
    m.Equation(x[5] - 24.299*x[64] <= 0)
    m.Equation(x[6] - 22.948*x[65] <= 0)
    m.Equation(x[7] - 16.095*x[66] <= 0)
    m.Equation(x[8] - 26.058*x[67] <= 0)
    m.Equation(x[31] - 29.053*x[68] <= 0)
    m.Equation(x[32] - 20.432*x[69] <= 0)
    m.Equation(x[33] - 24.628*x[70] <= 0)
    m.Equation(x[34] - 21.984*x[71] <= 0)
    m.Equation(x[35] - 19.157*x[72] <= 0)
    m.Equation(x[36] - 27.693*x[73] <= 0)
    m.Equation(x[37] - 16.595*x[74] <= 0)
    m.Equation(x[38] - 16.138*x[75] <= 0)
    m.Equation(x[39] - 15.438*x[76] <= 0)
    m.Equation(x[40] - 24.967*x[77] <= 0)
    m.Equation(x[41] - 21.954*x[78] <= 0)
    m.Equation(x[42] - 18.332*x[79] <= 0)
    m.Equation(x[15] + x[16] + x[17] + x[31] <= 68.602)
    m.Equation(x[18] + x[32] + x[33] <= 58.869)
    m.Equation(x[19] + x[20] + x[34] + x[35] <= 57.489)
    m.Equation(x[21] + x[22] + x[23] + x[36] <= 40.261)
    m.Equation(x[24] + x[25] + x[37] <= 27.181)
    m.Equation(x[26] + x[27] + x[28] + x[38] + x[39] <= 80.946)
    m.Equation(x[29] + x[30] + x[40] + x[41] + x[42] <= 42.558)
    m.Equation(x[0] + x[5] + x[31] + x[32] + x[37] + x[40] <= 48.8)
    m.Equation(x[1] + x[2] + x[34] + x[38] <= 223.644)
    m.Equation(x[3] + x[6] + x[33] + x[35] <= 50.43)
    m.Equation(x[7] + x[36] + x[39] + x[41] <= 36.333)
    m.Equation(x[4] + x[8] + x[42] <= 26.416)
    m.Equation(x[15] - x[0] - x[1] + x[19] + x[21] + x[24] + x[26] == 0)
    m.Equation(x[16] - x[2] - x[3] - x[4] + x[18] + x[20] + x[22] + x[25] + x[27] + x[29] == 0)
    m.Equation(x[17] - x[5] - x[6] - x[7] - x[8] + x[23] + x[28] + x[30] == 0)
    m.Equation(x[15] + x[19] + x[21] + x[24] + x[26] <= 133.906)
    m.Equation(x[16] + x[18] + x[20] + x[22] + x[25] + x[27] + x[29] <= 121.554)
    m.Equation(x[17] + x[23] + x[28] + x[30] <= 29.39)
    m.Minimize(4.762*x[15] - 10.862*x[0] - 10.385*x[1] - 10.385*x[2] - 10.509*x[3] - 10.783*x[4] - 10.862*x[5]
        - 10.509*x[6] - 9.198*x[7] - 10.783*x[8] + 4.762*x[16] + 4.762*x[17] + 5.558*x[18] + 3.795*x[19]
        + 3.795*x[20] + 7.031*x[21] + 7.031*x[22] + 7.031*x[23] + 5.195*x[24] + 5.195*x[25] + 6.343*x[26]
        + 6.343*x[27] + 6.343*x[28] + 2.521*x[29] + 2.521*x[30] - 6.1000000000000005*x[31] - 5.304*x[32]
        - 4.9510000000000005*x[33] - 6.59*x[34] - 6.714*x[35] - 2.1670000000000007*x[36] - 5.667*x[37]
        - 4.042*x[38] - 2.8550000000000004*x[39] - 8.341000000000001*x[40] - 6.6770000000000005*x[41]
        - 8.262*x[42] + 12.655*x[43] + 10.904*x[44] + 7.584*x[45] + 6.71*x[46] + 11.164*x[47]
        + 17.284*x[48] + 16.541*x[49] + 18.128*x[50] + 2.631*x[51] + 24.008*x[52] + 20.673*x[53]
        + 19.062*x[54] + 23.589*x[55] + 22.977*x[56] + 6.162*x[57] + 24.524*x[58] + 19.451*x[59]
        + 23.833*x[60] + 3.586*x[61] + 24.61*x[62] + 21.475*x[63] + 21.03*x[64] + 9.655*x[65]
        + 4.931*x[66] + 21.001*x[67] + 6.818*x[68] + 17.905*x[69] + 22.037*x[70] + 21.516*x[71]
        + 10.85*x[72] + 13.566*x[73] + 14.094*x[74] + 21.352*x[75] + 14.331*x[76] + 3.337*x[77]
        + 5.05*x[78] + 20.282*x[79])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
