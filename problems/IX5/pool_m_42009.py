"""pool_m_42009

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  141 variables (34 integer), 76 equations, 64 slacks
Model:        77 variables, 76 constraints (12 equalities), 322 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -1304.42511982, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_m_42009.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=39.452))
    x.append(m.Var(0, lb=0, ub=41.226))
    x.append(m.Var(0, lb=0, ub=63.714))
    x.append(m.Var(0, lb=0, ub=30.245))
    x.append(m.Var(0, lb=0, ub=25.413))
    x.append(m.Var(0, lb=0, ub=21.269))
    x.append(m.Var(0, lb=0, ub=31.212))
    x.append(m.Var(0, lb=0, ub=37.655))
    x.append(m.Var(0, lb=0, ub=89.646))
    x.append(m.Var(0, lb=0, ub=34.624))
    x.append(m.Var(0, lb=0, ub=31.941))
    x.append(m.Var(0, lb=0, ub=26.428))
    x.append(m.Var(0, lb=0, ub=185.795))
    x.append(m.Var(0, lb=0, ub=35.598))
    x.append(m.Var(2.8185000000000002, lb=0.822, ub=4.815))
    x.append(m.Var(3.2699999999999996, lb=1.786, ub=4.754))
    x.append(m.Var(3.1624999999999996, lb=1.406, ub=4.919))
    x.append(m.Var(2.8185000000000002, lb=0.822, ub=4.815))
    x.append(m.Var(3.2699999999999996, lb=1.786, ub=4.754))
    x.append(m.Var(3.1624999999999996, lb=1.406, ub=4.919))
    x.append(m.Var(2.8185000000000002, lb=0.822, ub=4.815))
    x.append(m.Var(3.2699999999999996, lb=1.786, ub=4.754))
    x.append(m.Var(3.1624999999999996, lb=1.406, ub=4.919))
    x.append(m.Var(0, lb=0, ub=39.991))
    x.append(m.Var(0, lb=0, ub=26.393))
    x.append(m.Var(0, lb=0, ub=33.576))
    x.append(m.Var(0, lb=0, ub=33.205))
    x.append(m.Var(0, lb=0, ub=39.638))
    x.append(m.Var(0, lb=0, ub=25.62))
    x.append(m.Var(0, lb=0, ub=27.306))
    x.append(m.Var(0, lb=0, ub=33.256))
    x.append(m.Var(0, lb=0, ub=34.794))
    x.append(m.Var(0, lb=0, ub=24.896))
    x.append(m.Var(0, lb=0, ub=31.835))
    x.append(m.Var(0, lb=0, ub=32.899))
    x.append(m.Var(0, lb=0, ub=20.612))
    x.append(m.Var(0, lb=0, ub=31.162))
    x.append(m.Var(0, lb=0, ub=28.472))
    x.append(m.Var(0, lb=0, ub=27.106))
    x.append(m.Var(0, lb=0, ub=37.414))
    x.append(m.Var(0, lb=0, ub=21.682))
    x.append(m.Var(0, lb=0, ub=15.835))
    x.append(m.Var(0, lb=0, ub=38.15))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(34)]
    m.Equation(0.822*x[24] + 1.568*x[31] + 3.582*x[34] + 4.815*x[37] - x[14]*(x[0] + x[1] + x[2] + x[3] + x[4]) == 0)
    m.Equation(1.786*x[24] + 2.404*x[31] + 4.248*x[34] + 2.282*x[37] - x[15]*(x[0] + x[1] + x[2] + x[3] + x[4]) == 0)
    m.Equation(4.633*x[24] + 4.142*x[31] + 4.919*x[34] + 2.246*x[37] - x[16]*(x[0] + x[1] + x[2] + x[3] + x[4]) == 0)
    m.Equation(0.822*x[25] + 1.304*x[27] + 1.027*x[29] + 1.568*x[32] + 3.582*x[35] + 4.815*x[38]
        - x[17]*(x[5] + x[6] + x[7] + x[8] + x[9]) == 0)
    m.Equation(1.786*x[25] + 3.804*x[27] + 4.754*x[29] + 2.404*x[32] + 4.248*x[35] + 2.282*x[38]
        - x[18]*(x[5] + x[6] + x[7] + x[8] + x[9]) == 0)
    m.Equation(4.633*x[25] + 4.183*x[27] + 3.416*x[29] + 4.142*x[32] + 4.919*x[35] + 2.246*x[38]
        - x[19]*(x[5] + x[6] + x[7] + x[8] + x[9]) == 0)
    m.Equation(1.394*x[23] + 0.822*x[26] + 1.304*x[28] + 1.027*x[30] + 1.568*x[33] + 3.582*x[36]
        - x[20]*(x[10] + x[11] + x[12] + x[13]) == 0)
    m.Equation(3.83*x[23] + 1.786*x[26] + 3.804*x[28] + 4.754*x[30] + 2.404*x[33] + 4.248*x[36]
        - x[21]*(x[10] + x[11] + x[12] + x[13]) == 0)
    m.Equation(1.406*x[23] + 4.633*x[26] + 4.183*x[28] + 3.416*x[30] + 4.142*x[33] + 4.919*x[36]
        - x[22]*(x[10] + x[11] + x[12] + x[13]) == 0)
    m.Equation(x[14]*x[0] - 2.095*x[0] - 2.095*x[5] - 2.095*x[10] + x[17]*x[5] + x[20]*x[10] <= 0)
    m.Equation(x[15]*x[0] - 3.641*x[0] - 3.641*x[5] - 3.641*x[10] + x[18]*x[5] + x[21]*x[10] <= 0)
    m.Equation(x[16]*x[0] - 2.332*x[0] - 2.332*x[5] - 2.332*x[10] + x[19]*x[5] + x[22]*x[10] <= 0)
    m.Equation(x[14]*x[1] - 2.693*x[1] - 2.693*x[6] + x[17]*x[6] <= 0)
    m.Equation(x[15]*x[1] - 3.014*x[1] - 3.014*x[6] + x[18]*x[6] <= 0)
    m.Equation(x[16]*x[1] - 4.3*x[1] - 4.3*x[6] + x[19]*x[6] <= 0)
    m.Equation(x[14]*x[2] - 2.85*x[2] - 2.85*x[7] - 2.85*x[11] - 1.8230000000000002*x[41] + x[17]*x[7] + x[20]*x[11] <= 0)
    m.Equation(1.6289999999999996*x[41] - 3.125*x[2] - 3.125*x[7] - 3.125*x[11] + x[15]*x[2] + x[18]*x[7]
        + x[21]*x[11] <= 0)
    m.Equation(x[16]*x[2] - 4.563*x[2] - 4.563*x[7] - 4.563*x[11] - 1.1469999999999998*x[41] + x[19]*x[7]
        + x[22]*x[11] <= 0)
    m.Equation(x[14]*x[3] - 1.98*x[3] - 1.98*x[8] - 1.98*x[12] + x[17]*x[8] + x[20]*x[12] <= 0)
    m.Equation(x[15]*x[3] - 3.601*x[3] - 3.601*x[8] - 3.601*x[12] + x[18]*x[8] + x[21]*x[12] <= 0)
    m.Equation(x[16]*x[3] - 3.767*x[3] - 3.767*x[8] - 3.767*x[12] + x[19]*x[8] + x[22]*x[12] <= 0)
    m.Equation(1.6079999999999999*x[42] - 1.974*x[4] - 1.974*x[9] - 1.974*x[13] - 0.5800000000000001*x[39]
        - 0.6699999999999999*x[40] + x[14]*x[4] + x[17]*x[9] + x[20]*x[13] <= 0)
    m.Equation(0.05699999999999994*x[39] - 3.773*x[4] - 3.773*x[9] - 3.773*x[13] + 0.030999999999999694*x[40]
        + 0.4750000000000001*x[42] + x[15]*x[4] + x[18]*x[9] + x[21]*x[13] <= 0)
    m.Equation(1.1789999999999998*x[40] - 3.004*x[4] - 3.004*x[9] - 3.004*x[13] - 1.598*x[39]
        + 1.9149999999999996*x[42] + x[16]*x[4] + x[19]*x[9] + x[22]*x[13] <= 0)
    m.Equation(x[23] - 39.991*x[43] <= 0)
    m.Equation(x[24] - 26.393*x[44] <= 0)
    m.Equation(x[25] - 33.576*x[45] <= 0)
    m.Equation(x[26] - 33.205*x[46] <= 0)
    m.Equation(x[27] - 39.638*x[47] <= 0)
    m.Equation(x[28] - 25.62*x[48] <= 0)
    m.Equation(x[29] - 27.306*x[49] <= 0)
    m.Equation(x[30] - 33.256*x[50] <= 0)
    m.Equation(x[31] - 34.794*x[51] <= 0)
    m.Equation(x[32] - 24.896*x[52] <= 0)
    m.Equation(x[33] - 31.835*x[53] <= 0)
    m.Equation(x[34] - 32.899*x[54] <= 0)
    m.Equation(x[35] - 20.612*x[55] <= 0)
    m.Equation(x[36] - 31.162*x[56] <= 0)
    m.Equation(x[37] - 28.472*x[57] <= 0)
    m.Equation(x[38] - 27.106*x[58] <= 0)
    m.Equation(x[0] - 39.452*x[59] <= 0)
    m.Equation(x[1] - 41.226*x[60] <= 0)
    m.Equation(x[2] - 63.714*x[61] <= 0)
    m.Equation(x[3] - 30.245*x[62] <= 0)
    m.Equation(x[4] - 25.413*x[63] <= 0)
    m.Equation(x[5] - 21.269*x[64] <= 0)
    m.Equation(x[6] - 31.212*x[65] <= 0)
    m.Equation(x[7] - 37.655*x[66] <= 0)
    m.Equation(x[8] - 89.646*x[67] <= 0)
    m.Equation(x[9] - 34.624*x[68] <= 0)
    m.Equation(x[10] - 31.941*x[69] <= 0)
    m.Equation(x[11] - 26.428*x[70] <= 0)
    m.Equation(x[12] - 185.795*x[71] <= 0)
    m.Equation(x[13] - 35.598*x[72] <= 0)
    m.Equation(x[39] - 37.414*x[73] <= 0)
    m.Equation(x[40] - 21.682*x[74] <= 0)
    m.Equation(x[41] - 15.835*x[75] <= 0)
    m.Equation(x[42] - 38.15*x[76] <= 0)
    m.Equation(x[23] + x[39] <= 41.276)
    m.Equation(x[24] + x[25] + x[26] <= 52.365)
    m.Equation(x[27] + x[28] + x[40] <= 46.833)
    m.Equation(x[29] + x[30] + x[41] <= 32.986)
    m.Equation(x[31] + x[32] + x[33] <= 57.11)
    m.Equation(x[34] + x[35] + x[36] + x[42] <= 90.316)
    m.Equation(x[37] + x[38] <= 28.602)
    m.Equation(x[0] + x[5] + x[10] <= 10.001)
    m.Equation(x[1] + x[6] <= 44.65)
    m.Equation(x[2] + x[7] + x[11] + x[41] <= 57.137)
    m.Equation(x[3] + x[8] + x[12] <= 211.179)
    m.Equation(x[4] + x[9] + x[13] + x[39] + x[40] + x[42] <= 21.584)
    m.Equation(x[24] - x[0] - x[1] - x[2] - x[3] - x[4] + x[31] + x[34] + x[37] == 0)
    m.Equation(x[25] - x[5] - x[6] - x[7] - x[8] - x[9] + x[27] + x[29] + x[32] + x[35] + x[38] == 0)
    m.Equation(x[23] - x[10] - x[11] - x[12] - x[13] + x[26] + x[28] + x[30] + x[33] + x[36] == 0)
    m.Equation(x[24] + x[31] + x[34] + x[37] <= 90.444)
    m.Equation(x[25] + x[27] + x[29] + x[32] + x[35] + x[38] <= 92.965)
    m.Equation(x[23] + x[26] + x[28] + x[30] + x[33] + x[36] <= 131.352)
    m.Minimize(6.604*x[23] - 11.6*x[0] - 9.429*x[1] - 9.32*x[2] - 10.228*x[3] - 11.803*x[4] - 11.6*x[5] - 9.429*x[6]
        - 9.32*x[7] - 10.228*x[8] - 11.803*x[9] - 11.6*x[10] - 9.32*x[11] - 10.228*x[12] - 11.803*x[13]
        + 6.782*x[24] + 6.782*x[25] + 6.782*x[26] + 5.056*x[27] + 5.056*x[28] + 4.982*x[29] + 4.982*x[30]
        + 5.674*x[31] + 5.674*x[32] + 5.674*x[33] + 2.94*x[34] + 2.94*x[35] + 2.94*x[36] + 5.805*x[37]
        + 5.805*x[38] - 5.199000000000001*x[39] - 6.747000000000001*x[40] - 4.338*x[41]
        - 8.863000000000001*x[42] + 23.719*x[43] + 13.886*x[44] + 11.993*x[45] + 21.291*x[46]
        + 21.082*x[47] + 7.826*x[48] + 8.252*x[49] + 11.81*x[50] + 5.779*x[51] + 17.377*x[52]
        + 3.935*x[53] + 24.456*x[54] + 17.146*x[55] + 9.119*x[56] + 14.249*x[57] + 5.062*x[58]
        + 12.374*x[59] + 23.406*x[60] + 23.387*x[61] + 6.145*x[62] + 22.63*x[63] + 17.193*x[64]
        + 12.948*x[65] + 5.724*x[66] + 8.146*x[67] + 18.613*x[68] + 20.268*x[69] + 8.624*x[70]
        + 12.12*x[71] + 16.521*x[72] + 20.715*x[73] + 3.594*x[74] + 21.602*x[75] + 9.868*x[76])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
