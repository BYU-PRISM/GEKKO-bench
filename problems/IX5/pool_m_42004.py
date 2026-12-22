"""pool_m_42004

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  147 variables (36 integer), 78 equations, 66 slacks
Model:        81 variables, 78 constraints (12 equalities), 340 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -1366.86079825, best known (Gekko with APOPT, feasible in the source model)
Checked:      model equals the source; feasible, better than the previous reference
Source:       pool_m_42004.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=95.088))
    x.append(m.Var(0, lb=0, ub=34.957))
    x.append(m.Var(0, lb=0, ub=36.291))
    x.append(m.Var(0, lb=0, ub=39.487))
    x.append(m.Var(0, lb=0, ub=36.779))
    x.append(m.Var(0, lb=0, ub=147.602))
    x.append(m.Var(0, lb=0, ub=24.053))
    x.append(m.Var(0, lb=0, ub=37.572))
    x.append(m.Var(0, lb=0, ub=15.766))
    x.append(m.Var(0, lb=0, ub=41.384))
    x.append(m.Var(0, lb=0, ub=20.837))
    x.append(m.Var(0, lb=0, ub=17.481))
    x.append(m.Var(2.5385, lb=0.534, ub=4.543))
    x.append(m.Var(2.4444999999999997, lb=0.621, ub=4.268))
    x.append(m.Var(2.6275, lb=0.765, ub=4.49))
    x.append(m.Var(2.5385, lb=0.534, ub=4.543))
    x.append(m.Var(2.4444999999999997, lb=0.621, ub=4.268))
    x.append(m.Var(2.6275, lb=0.765, ub=4.49))
    x.append(m.Var(2.5385, lb=0.534, ub=4.543))
    x.append(m.Var(2.4444999999999997, lb=0.621, ub=4.268))
    x.append(m.Var(2.6275, lb=0.765, ub=4.49))
    x.append(m.Var(0, lb=0, ub=21.678))
    x.append(m.Var(0, lb=0, ub=20.82))
    x.append(m.Var(0, lb=0, ub=34.559))
    x.append(m.Var(0, lb=0, ub=35.529))
    x.append(m.Var(0, lb=0, ub=37.553))
    x.append(m.Var(0, lb=0, ub=46.245))
    x.append(m.Var(0, lb=0, ub=37.46))
    x.append(m.Var(0, lb=0, ub=36.799))
    x.append(m.Var(0, lb=0, ub=33.134))
    x.append(m.Var(0, lb=0, ub=23.952))
    x.append(m.Var(0, lb=0, ub=38.255))
    x.append(m.Var(0, lb=0, ub=43.937))
    x.append(m.Var(0, lb=0, ub=33.113))
    x.append(m.Var(0, lb=0, ub=34.073))
    x.append(m.Var(0, lb=0, ub=34.557))
    x.append(m.Var(0, lb=0, ub=26.613))
    x.append(m.Var(0, lb=0, ub=37.577))
    x.append(m.Var(0, lb=0, ub=32.585))
    x.append(m.Var(0, lb=0, ub=29.511))
    x.append(m.Var(0, lb=0, ub=20.333))
    x.append(m.Var(0, lb=0, ub=25.504))
    x.append(m.Var(0, lb=0, ub=34.262))
    x.append(m.Var(0, lb=0, ub=19.623))
    x.append(m.Var(0, lb=0, ub=27.565))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(36)]
    m.Equation(2.712*x[23] + 2.755*x[25] + 1.481*x[28] + 2.383*x[31] + 3.118*x[34] - x[12]*(x[0] + x[1] + x[2] + x[3]) == 0)
    m.Equation(1.457*x[23] + 4.268*x[25] + 3.499*x[28] + 0.837*x[31] + 3.005*x[34] - x[13]*(x[0] + x[1] + x[2] + x[3]) == 0)
    m.Equation(1.264*x[23] + 1.312*x[25] + 4.49*x[28] + 4.047*x[31] + 0.765*x[34] - x[14]*(x[0] + x[1] + x[2] + x[3]) == 0)
    m.Equation(4.543*x[21] + 2.712*x[24] + 2.755*x[26] + 0.534*x[30] + 2.383*x[32] + 3.118*x[35]
        - x[15]*(x[4] + x[5] + x[6]) == 0)
    m.Equation(0.621*x[21] + 1.457*x[24] + 4.268*x[26] + 3.515*x[30] + 0.837*x[32] + 3.005*x[35]
        - x[16]*(x[4] + x[5] + x[6]) == 0)
    m.Equation(3.94*x[21] + 1.264*x[24] + 1.312*x[26] + 3.511*x[30] + 4.047*x[32] + 0.765*x[35]
        - x[17]*(x[4] + x[5] + x[6]) == 0)
    m.Equation(4.543*x[22] + 2.755*x[27] + 1.481*x[29] + 2.383*x[33] + 3.118*x[36]
        - x[18]*(x[7] + x[8] + x[9] + x[10] + x[11]) == 0)
    m.Equation(0.621*x[22] + 4.268*x[27] + 3.499*x[29] + 0.837*x[33] + 3.005*x[36]
        - x[19]*(x[7] + x[8] + x[9] + x[10] + x[11]) == 0)
    m.Equation(3.94*x[22] + 1.312*x[27] + 4.49*x[29] + 4.047*x[33] + 0.765*x[36]
        - x[20]*(x[7] + x[8] + x[9] + x[10] + x[11]) == 0)
    m.Equation(x[12]*x[0] - 2.98*x[0] - 2.98*x[7] - 0.2679999999999998*x[39] + x[18]*x[7] <= 0)
    m.Equation(x[13]*x[0] - 2.915*x[0] - 2.915*x[7] - 1.458*x[39] + x[19]*x[7] <= 0)
    m.Equation(x[14]*x[0] - 1.811*x[0] - 1.811*x[7] - 0.5469999999999999*x[39] + x[20]*x[7] <= 0)
    m.Equation(0.24900000000000055*x[37] - 4.294*x[1] - 4.294*x[4] - 4.294*x[8] + x[12]*x[1] + x[15]*x[4] + x[18]*x[8] <= 0)
    m.Equation(x[13]*x[1] - 0.967*x[1] - 0.967*x[4] - 0.967*x[8] - 0.346*x[37] + x[16]*x[4] + x[19]*x[8] <= 0)
    m.Equation(0.016999999999999904*x[37] - 3.923*x[1] - 3.923*x[4] - 3.923*x[8] + x[14]*x[1] + x[17]*x[4]
        + x[20]*x[8] <= 0)
    m.Equation(x[15]*x[5] - 2.687*x[5] - 2.687*x[9] - 2.1529999999999996*x[41] - 0.3039999999999998*x[42] + x[18]*x[9] <= 0)
    m.Equation(1.105*x[41] - 2.41*x[5] - 2.41*x[9] - 1.5730000000000002*x[42] + x[16]*x[5] + x[19]*x[9] <= 0)
    m.Equation(0.44799999999999995*x[41] - 3.063*x[5] - 3.063*x[9] + 0.9839999999999995*x[42] + x[17]*x[5]
        + x[20]*x[9] <= 0)
    m.Equation(1.5060000000000002*x[38] - 3.037*x[2] - 3.037*x[6] - 3.037*x[10] - 0.6539999999999999*x[43]
        + x[12]*x[2] + x[15]*x[6] + x[18]*x[10] <= 0)
    m.Equation(x[13]*x[2] - 2.707*x[2] - 2.707*x[6] - 2.707*x[10] - 2.086*x[38] - 1.8699999999999999*x[43]
        + x[16]*x[6] + x[19]*x[10] <= 0)
    m.Equation(1.802*x[38] - 2.138*x[2] - 2.138*x[6] - 2.138*x[10] + 1.9089999999999998*x[43] + x[14]*x[2]
        + x[17]*x[6] + x[20]*x[10] <= 0)
    m.Equation(x[12]*x[3] - 3.141*x[3] - 3.141*x[11] - 0.4289999999999998*x[40] - 0.758*x[44] + x[18]*x[11] <= 0)
    m.Equation(x[13]*x[3] - 2.238*x[3] - 2.238*x[11] - 0.7809999999999999*x[40] - 1.401*x[44] + x[19]*x[11] <= 0)
    m.Equation(1.1899999999999995*x[44] - 2.857*x[3] - 2.857*x[11] - 1.5930000000000002*x[40] + x[14]*x[3]
        + x[20]*x[11] <= 0)
    m.Equation(x[21] - 21.678*x[45] <= 0)
    m.Equation(x[22] - 20.82*x[46] <= 0)
    m.Equation(x[23] - 34.559*x[47] <= 0)
    m.Equation(x[24] - 35.529*x[48] <= 0)
    m.Equation(x[25] - 37.553*x[49] <= 0)
    m.Equation(x[26] - 46.245*x[50] <= 0)
    m.Equation(x[27] - 37.46*x[51] <= 0)
    m.Equation(x[28] - 36.799*x[52] <= 0)
    m.Equation(x[29] - 33.134*x[53] <= 0)
    m.Equation(x[30] - 23.952*x[54] <= 0)
    m.Equation(x[31] - 38.255*x[55] <= 0)
    m.Equation(x[32] - 43.937*x[56] <= 0)
    m.Equation(x[33] - 33.113*x[57] <= 0)
    m.Equation(x[34] - 34.073*x[58] <= 0)
    m.Equation(x[35] - 34.557*x[59] <= 0)
    m.Equation(x[36] - 26.613*x[60] <= 0)
    m.Equation(x[0] - 95.088*x[61] <= 0)
    m.Equation(x[1] - 34.957*x[62] <= 0)
    m.Equation(x[2] - 36.291*x[63] <= 0)
    m.Equation(x[3] - 39.487*x[64] <= 0)
    m.Equation(x[4] - 36.779*x[65] <= 0)
    m.Equation(x[5] - 147.602*x[66] <= 0)
    m.Equation(x[6] - 24.053*x[67] <= 0)
    m.Equation(x[7] - 37.572*x[68] <= 0)
    m.Equation(x[8] - 15.766*x[69] <= 0)
    m.Equation(x[9] - 41.384*x[70] <= 0)
    m.Equation(x[10] - 20.837*x[71] <= 0)
    m.Equation(x[11] - 17.481*x[72] <= 0)
    m.Equation(x[37] - 37.577*x[73] <= 0)
    m.Equation(x[38] - 32.585*x[74] <= 0)
    m.Equation(x[39] - 29.511*x[75] <= 0)
    m.Equation(x[40] - 20.333*x[76] <= 0)
    m.Equation(x[41] - 25.504*x[77] <= 0)
    m.Equation(x[42] - 34.262*x[78] <= 0)
    m.Equation(x[43] - 19.623*x[79] <= 0)
    m.Equation(x[44] - 27.565*x[80] <= 0)
    m.Equation(x[21] + x[22] + x[37] + x[38] <= 42.522)
    m.Equation(x[23] + x[24] + x[39] + x[40] <= 69.833)
    m.Equation(x[25] + x[26] + x[27] <= 86.948)
    m.Equation(x[28] + x[29] <= 10.001)
    m.Equation(x[30] + x[41] <= 35.264)
    m.Equation(x[31] + x[32] + x[33] + x[42] + x[43] + x[44] <= 77.347)
    m.Equation(x[34] + x[35] + x[36] <= 23.976)
    m.Equation(x[0] + x[7] + x[39] <= 75.111)
    m.Equation(x[1] + x[4] + x[8] + x[37] <= 15.939)
    m.Equation(x[5] + x[9] + x[41] + x[42] <= 198.196)
    m.Equation(x[2] + x[6] + x[10] + x[38] + x[43] <= 39.835)
    m.Equation(x[3] + x[11] + x[40] + x[44] <= 10.001)
    m.Equation(x[23] - x[0] - x[1] - x[2] - x[3] + x[25] + x[28] + x[31] + x[34] == 0)
    m.Equation(x[21] - x[4] - x[5] - x[6] + x[24] + x[26] + x[30] + x[32] + x[35] == 0)
    m.Equation(x[22] - x[7] - x[8] - x[9] - x[10] - x[11] + x[27] + x[29] + x[33] + x[36] == 0)
    m.Equation(x[23] + x[25] + x[28] + x[31] + x[34] <= 96.822)
    m.Equation(x[21] + x[24] + x[26] + x[30] + x[32] + x[35] <= 102.677)
    m.Equation(x[22] + x[27] + x[29] + x[33] + x[36] <= 54.775)
    m.Minimize(5.804*x[21] - 10.905*x[0] - 11.622*x[1] - 12.443*x[2] - 11.531*x[3] - 11.622*x[4] - 11.258*x[5]
        - 12.443*x[6] - 10.905*x[7] - 11.622*x[8] - 11.258*x[9] - 12.443*x[10] - 11.531*x[11]
        + 5.804*x[22] + 7.311*x[23] + 7.311*x[24] + 5.905*x[25] + 5.905*x[26] + 5.905*x[27] + 5.775*x[28]
        + 5.775*x[29] + 6.588*x[30] + 6.68*x[31] + 6.68*x[32] + 6.68*x[33] + 7.189*x[34] + 7.189*x[35]
        + 7.189*x[36] - 5.818*x[37] - 6.638999999999999*x[38] - 3.5939999999999994*x[39]
        - 4.220000000000001*x[40] - 4.669999999999999*x[41] - 4.577999999999999*x[42] - 5.763*x[43]
        - 4.851000000000001*x[44] + 17.732*x[45] + 16.858*x[46] + 18.955*x[47] + 13.407*x[48]
        + 23.305*x[49] + 16.367*x[50] + 3.158*x[51] + 19.394*x[52] + 21.718*x[53] + 5.915*x[54]
        + 20.966*x[55] + 7.606*x[56] + 20.512*x[57] + 23.704*x[58] + 6.587*x[59] + 9.249*x[60]
        + 13.902*x[61] + 19.554*x[62] + 24.91*x[63] + 17.345*x[64] + 9.197*x[65] + 18.191*x[66]
        + 22.453*x[67] + 14.113*x[68] + 5.148*x[69] + 12.354*x[70] + 23.166*x[71] + 24.582*x[72]
        + 17.146*x[73] + 24.773*x[74] + 7.561*x[75] + 2.056*x[76] + 16.146*x[77] + 14.489*x[78]
        + 12.279*x[79] + 23.135*x[80])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
