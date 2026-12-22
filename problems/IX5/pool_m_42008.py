"""pool_m_42008

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  141 variables (34 integer), 76 equations, 64 slacks
Model:        77 variables, 76 constraints (12 equalities), 321 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -1506.14533668, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_m_42008.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=28.34))
    x.append(m.Var(0, lb=0, ub=73.831))
    x.append(m.Var(0, lb=0, ub=34.998))
    x.append(m.Var(0, lb=0, ub=30.468))
    x.append(m.Var(0, lb=0, ub=124.947))
    x.append(m.Var(0, lb=0, ub=22.753))
    x.append(m.Var(0, lb=0, ub=68.316))
    x.append(m.Var(0, lb=0, ub=60.633))
    x.append(m.Var(2.7215000000000003, lb=0.812, ub=4.631))
    x.append(m.Var(3.223, lb=2.079, ub=4.367))
    x.append(m.Var(3.196, lb=1.396, ub=4.996))
    x.append(m.Var(2.7215000000000003, lb=0.812, ub=4.631))
    x.append(m.Var(3.223, lb=2.079, ub=4.367))
    x.append(m.Var(3.196, lb=1.396, ub=4.996))
    x.append(m.Var(2.7215000000000003, lb=0.812, ub=4.631))
    x.append(m.Var(3.223, lb=2.079, ub=4.367))
    x.append(m.Var(3.196, lb=1.396, ub=4.996))
    x.append(m.Var(0, lb=0, ub=37.799))
    x.append(m.Var(0, lb=0, ub=40.663))
    x.append(m.Var(0, lb=0, ub=26.506))
    x.append(m.Var(0, lb=0, ub=39.285))
    x.append(m.Var(0, lb=0, ub=26.603))
    x.append(m.Var(0, lb=0, ub=34.481))
    x.append(m.Var(0, lb=0, ub=40.676))
    x.append(m.Var(0, lb=0, ub=23.356))
    x.append(m.Var(0, lb=0, ub=22.487))
    x.append(m.Var(0, lb=0, ub=35.303))
    x.append(m.Var(0, lb=0, ub=32.232))
    x.append(m.Var(0, lb=0, ub=29.285))
    x.append(m.Var(0, lb=0, ub=35.845))
    x.append(m.Var(0, lb=0, ub=36.257))
    x.append(m.Var(0, lb=0, ub=38.994))
    x.append(m.Var(0, lb=0, ub=34.751))
    x.append(m.Var(0, lb=0, ub=29.541))
    x.append(m.Var(0, lb=0, ub=22.926))
    x.append(m.Var(0, lb=0, ub=38.008))
    x.append(m.Var(0, lb=0, ub=17.82))
    x.append(m.Var(0, lb=0, ub=38.219))
    x.append(m.Var(0, lb=0, ub=37.175))
    x.append(m.Var(0, lb=0, ub=15.406))
    x.append(m.Var(0, lb=0, ub=24.406))
    x.append(m.Var(0, lb=0, ub=29.376))
    x.append(m.Var(0, lb=0, ub=24.136))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(34)]
    m.Equation(2.479*x[19] + 4.553*x[22] + 2.024*x[25] + 1.545*x[27] + 4.631*x[29] - x[8]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(3.537*x[19] + 2.079*x[22] + 4.114*x[25] + 3.44*x[27] + 4.367*x[29] - x[9]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(4.436*x[19] + 1.783*x[22] + 1.396*x[25] + 4.996*x[27] + 2.727*x[29] - x[10]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(0.812*x[17] + 2.479*x[20] + 4.553*x[23] + 4.631*x[30] - x[11]*(x[3] + x[4]) == 0)
    m.Equation(3.534*x[17] + 3.537*x[20] + 2.079*x[23] + 4.367*x[30] - x[12]*(x[3] + x[4]) == 0)
    m.Equation(1.801*x[17] + 4.436*x[20] + 1.783*x[23] + 2.727*x[30] - x[13]*(x[3] + x[4]) == 0)
    m.Equation(0.812*x[18] + 2.479*x[21] + 4.431*x[24] + 2.024*x[26] + 1.545*x[28] + 4.631*x[31]
        - x[14]*(x[5] + x[6] + x[7]) == 0)
    m.Equation(3.534*x[18] + 3.537*x[21] + 3.266*x[24] + 4.114*x[26] + 3.44*x[28] + 4.367*x[31]
        - x[15]*(x[5] + x[6] + x[7]) == 0)
    m.Equation(1.801*x[18] + 4.436*x[21] + 1.967*x[24] + 1.396*x[26] + 4.996*x[28] + 2.727*x[31]
        - x[16]*(x[5] + x[6] + x[7]) == 0)
    m.Equation(1.63*x[34] - 2.923*x[0] - 2.923*x[5] + 1.7080000000000002*x[39] + x[8]*x[0] + x[14]*x[5] <= 0)
    m.Equation(0.7410000000000001*x[39] - 3.626*x[0] - 3.626*x[5] - 1.5469999999999997*x[34] + x[9]*x[0] + x[15]*x[5] <= 0)
    m.Equation(x[10]*x[0] - 3.565*x[0] - 3.565*x[5] - 1.782*x[34] - 0.8380000000000001*x[39] + x[16]*x[5] <= 0)
    m.Equation(1.613*x[35] - 2.94*x[1] - 2.94*x[3] - 2.94*x[6] + 1.6910000000000003*x[41] + x[8]*x[1] + x[11]*x[3]
        + x[14]*x[6] <= 0)
    m.Equation(0.742*x[41] - 3.625*x[1] - 3.625*x[3] - 3.625*x[6] - 1.5459999999999998*x[35] + x[9]*x[1] + x[12]*x[3]
        + x[15]*x[6] <= 0)
    m.Equation(x[10]*x[1] - 3.345*x[1] - 3.345*x[3] - 3.345*x[6] - 1.5620000000000003*x[35] - 0.6180000000000003*x[41]
        + x[13]*x[3] + x[16]*x[6] <= 0)
    m.Equation(1.331*x[37] - 3.1*x[2] - 3.1*x[4] - 3.1*x[7] + 1.5310000000000001*x[42] + x[8]*x[2] + x[11]*x[4]
        + x[14]*x[7] <= 0)
    m.Equation(0.6269999999999998*x[42] - 3.74*x[2] - 3.74*x[4] - 3.74*x[7] - 0.4740000000000002*x[37] + x[9]*x[2]
        + x[12]*x[4] + x[15]*x[7] <= 0)
    m.Equation(0.05699999999999994*x[42] - 2.67*x[2] - 2.67*x[4] - 2.67*x[7] - 0.7029999999999998*x[37] + x[10]*x[2]
        + x[13]*x[4] + x[16]*x[7] <= 0)
    m.Equation(x[17] - 37.799*x[43] <= 0)
    m.Equation(x[18] - 40.663*x[44] <= 0)
    m.Equation(x[19] - 26.506*x[45] <= 0)
    m.Equation(x[20] - 39.285*x[46] <= 0)
    m.Equation(x[21] - 26.603*x[47] <= 0)
    m.Equation(x[22] - 34.481*x[48] <= 0)
    m.Equation(x[23] - 40.676*x[49] <= 0)
    m.Equation(x[24] - 23.356*x[50] <= 0)
    m.Equation(x[25] - 22.487*x[51] <= 0)
    m.Equation(x[26] - 35.303*x[52] <= 0)
    m.Equation(x[27] - 32.232*x[53] <= 0)
    m.Equation(x[28] - 29.285*x[54] <= 0)
    m.Equation(x[29] - 35.845*x[55] <= 0)
    m.Equation(x[30] - 36.257*x[56] <= 0)
    m.Equation(x[31] - 38.994*x[57] <= 0)
    m.Equation(x[0] - 28.34*x[58] <= 0)
    m.Equation(x[1] - 73.831*x[59] <= 0)
    m.Equation(x[2] - 34.998*x[60] <= 0)
    m.Equation(x[3] - 30.468*x[61] <= 0)
    m.Equation(x[4] - 124.947*x[62] <= 0)
    m.Equation(x[5] - 22.753*x[63] <= 0)
    m.Equation(x[6] - 68.316*x[64] <= 0)
    m.Equation(x[7] - 60.633*x[65] <= 0)
    m.Equation(x[32] - 34.751*x[66] <= 0)
    m.Equation(x[33] - 29.541*x[67] <= 0)
    m.Equation(x[34] - 22.926*x[68] <= 0)
    m.Equation(x[35] - 38.008*x[69] <= 0)
    m.Equation(x[36] - 17.82*x[70] <= 0)
    m.Equation(x[37] - 38.219*x[71] <= 0)
    m.Equation(x[38] - 37.175*x[72] <= 0)
    m.Equation(x[39] - 15.406*x[73] <= 0)
    m.Equation(x[40] - 24.406*x[74] <= 0)
    m.Equation(x[41] - 29.376*x[75] <= 0)
    m.Equation(x[42] - 24.136*x[76] <= 0)
    m.Equation(x[17] + x[18] + x[32] <= 62.528)
    m.Equation(x[19] + x[20] + x[21] + x[33] <= 47.921)
    m.Equation(x[22] + x[23] + x[34] + x[35] <= 52.002)
    m.Equation(x[24] + x[36] + x[37] <= 32.327)
    m.Equation(x[25] + x[26] <= 16.607)
    m.Equation(x[27] + x[28] <= 58.94)
    m.Equation(x[29] + x[30] + x[31] + x[38] + x[39] + x[40] + x[41] + x[42] <= 112.368)
    m.Equation(x[32] + x[33] + x[36] + x[38] <= 31.736)
    m.Equation(x[0] + x[5] + x[34] + x[39] <= 10.001)
    m.Equation(x[40] <= 18.138)
    m.Equation(x[1] + x[3] + x[6] + x[35] + x[41] <= 127.966)
    m.Equation(x[2] + x[4] + x[7] + x[37] + x[42] <= 172.241)
    m.Equation(x[19] - x[0] - x[1] - x[2] + x[22] + x[25] + x[27] + x[29] == 0)
    m.Equation(x[17] - x[3] - x[4] + x[20] + x[23] + x[30] == 0)
    m.Equation(x[18] - x[5] - x[6] - x[7] + x[21] + x[24] + x[26] + x[28] + x[31] == 0)
    m.Equation(x[19] + x[22] + x[25] + x[27] + x[29] <= 91.232)
    m.Equation(x[17] + x[20] + x[23] + x[30] <= 110.59)
    m.Equation(x[18] + x[21] + x[24] + x[26] + x[28] + x[31] <= 96.028)
    m.Equation(-(4.178999999999999*x[32]) - 2.5119999999999996*x[33] - 0.5599999999999996*x[36]
        - 0.35999999999999943*x[38] <= 0)
    m.Equation(0.18200000000000038*x[38] - 0.6509999999999998*x[32] - 0.6479999999999997*x[33]
        - 0.9189999999999996*x[36] <= 0)
    m.Equation(2.042*x[33] - 0.5930000000000002*x[32] - 0.42700000000000005*x[36] + 0.33299999999999974*x[38] <= 0)
    m.Equation(-(0.11799999999999944*x[40]) <= 0)
    m.Equation(-(0.004999999999999893*x[40]) <= 0)
    m.Equation(-(0.133*x[40]) <= 0)
    m.Minimize(7.122*x[17] - 9.737*x[0] - 10.212*x[1] - 11.347*x[2] - 10.212*x[3] - 11.347*x[4] - 9.737*x[5]
        - 10.212*x[6] - 11.347*x[7] + 7.122*x[18] + 4.933*x[19] + 4.933*x[20] + 4.933*x[21] + 5.997*x[22]
        + 5.997*x[23] + 5.645*x[24] + 6.376*x[25] + 6.376*x[26] + 5.33*x[27] + 5.33*x[28] + 4.402*x[29]
        + 4.402*x[30] + 4.402*x[31] - 2.2040000000000006*x[32] - 4.393000000000001*x[33] - 3.74*x[34]
        - 4.215*x[35] - 3.681000000000001*x[36] - 5.702*x[37] - 4.924*x[38] - 5.335*x[39] - 4.082*x[40]
        - 5.81*x[41] - 6.944999999999999*x[42] + 6.075*x[43] + 19.86*x[44] + 7.704*x[45] + 2.528*x[46]
        + 12.681*x[47] + 11.055*x[48] + 13.765*x[49] + 19.499*x[50] + 12.871*x[51] + 4.045*x[52]
        + 16.962*x[53] + 7.81*x[54] + 17.826*x[55] + 13.391*x[56] + 14.69*x[57] + 24.224*x[58]
        + 8.993*x[59] + 4.233*x[60] + 4.249*x[61] + 2.762*x[62] + 19.471*x[63] + 23.23*x[64]
        + 24.951*x[65] + 10.962*x[66] + 3.594*x[67] + 5.303*x[68] + 9.367*x[69] + 23.879*x[70]
        + 13.722*x[71] + 10.55*x[72] + 20.876*x[73] + 22.344*x[74] + 9.821*x[75] + 17.645*x[76])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
