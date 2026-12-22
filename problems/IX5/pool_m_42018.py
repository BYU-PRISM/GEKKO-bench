"""pool_m_42018

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  136 variables (35 integer), 69 equations, 60 slacks
Model:        76 variables, 69 constraints (9 equalities), 298 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -837.379361895, best known (SCIP on the source file)
Checked:      model equals the source; not solved in the time limit
Source:       pool_m_42018.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=28.91))
    x.append(m.Var(0, lb=0, ub=19.737))
    x.append(m.Var(0, lb=0, ub=23.354))
    x.append(m.Var(0, lb=0, ub=30.349))
    x.append(m.Var(0, lb=0, ub=28.36))
    x.append(m.Var(0, lb=0, ub=30.836))
    x.append(m.Var(0, lb=0, ub=24.77))
    x.append(m.Var(0, lb=0, ub=25.92))
    x.append(m.Var(0, lb=0, ub=66.723))
    x.append(m.Var(0, lb=0, ub=33.704))
    x.append(m.Var(0, lb=0, ub=69.859))
    x.append(m.Var(2.8914999999999997, lb=0.922, ub=4.861))
    x.append(m.Var(2.5395, lb=1.039, ub=4.04))
    x.append(m.Var(2.8914999999999997, lb=0.922, ub=4.861))
    x.append(m.Var(2.5395, lb=1.039, ub=4.04))
    x.append(m.Var(2.8914999999999997, lb=0.922, ub=4.861))
    x.append(m.Var(2.5395, lb=1.039, ub=4.04))
    x.append(m.Var(0, lb=0, ub=18.825))
    x.append(m.Var(0, lb=0, ub=37.564))
    x.append(m.Var(0, lb=0, ub=35.739))
    x.append(m.Var(0, lb=0, ub=36.671))
    x.append(m.Var(0, lb=0, ub=29.72))
    x.append(m.Var(0, lb=0, ub=44.746))
    x.append(m.Var(0, lb=0, ub=39.449))
    x.append(m.Var(0, lb=0, ub=19.143))
    x.append(m.Var(0, lb=0, ub=33.925))
    x.append(m.Var(0, lb=0, ub=20.21))
    x.append(m.Var(0, lb=0, ub=33.11))
    x.append(m.Var(0, lb=0, ub=17.092))
    x.append(m.Var(0, lb=0, ub=32.598))
    x.append(m.Var(0, lb=0, ub=36.417))
    x.append(m.Var(0, lb=0, ub=25.023))
    x.append(m.Var(0, lb=0, ub=33.092))
    x.append(m.Var(0, lb=0, ub=24.375))
    x.append(m.Var(0, lb=0, ub=20.791))
    x.append(m.Var(0, lb=0, ub=15.882))
    x.append(m.Var(0, lb=0, ub=21.715))
    x.append(m.Var(0, lb=0, ub=28.534))
    x.append(m.Var(0, lb=0, ub=15.7))
    x.append(m.Var(0, lb=0, ub=17.372))
    x.append(m.Var(0, lb=0, ub=24.001))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(35)]
    m.Equation(0.922*x[17] + 4.451*x[20] + 4.459*x[25] + 1.082*x[28] - x[11]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(1.89*x[17] + 1.039*x[20] + 2.903*x[25] + 4.04*x[28] - x[12]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(0.922*x[18] + 4.451*x[21] + 1.899*x[23] + 4.459*x[26] + 1.082*x[29] + 1.9*x[31] + 4.861*x[33]
        - x[13]*(x[3] + x[4] + x[5]) == 0)
    m.Equation(1.89*x[18] + 1.039*x[21] + 2.989*x[23] + 2.903*x[26] + 4.04*x[29] + 1.224*x[31] + 3.669*x[33]
        - x[14]*(x[3] + x[4] + x[5]) == 0)
    m.Equation(0.922*x[19] + 4.451*x[22] + 1.899*x[24] + 4.459*x[27] + 1.082*x[30] + 1.9*x[32] + 4.861*x[34]
        - x[15]*(x[6] + x[7] + x[8] + x[9] + x[10]) == 0)
    m.Equation(1.89*x[19] + 1.039*x[22] + 2.989*x[24] + 2.903*x[27] + 4.04*x[30] + 1.224*x[32] + 3.669*x[34]
        - x[16]*(x[6] + x[7] + x[8] + x[9] + x[10]) == 0)
    m.Equation(x[15]*x[6] - 1.358*x[6] - 0.43600000000000005*x[35] <= 0)
    m.Equation(x[16]*x[6] - 2.025*x[6] - 0.135*x[35] <= 0)
    m.Equation(x[15]*x[7] - 2.916*x[7] <= 0)
    m.Equation(x[16]*x[7] - 2.599*x[7] <= 0)
    m.Equation(x[11]*x[0] - 2.489*x[0] - 2.489*x[3] - 2.489*x[8] + x[13]*x[3] + x[15]*x[8] <= 0)
    m.Equation(x[12]*x[0] - 2.52*x[0] - 2.52*x[3] - 2.52*x[8] + x[14]*x[3] + x[16]*x[8] <= 0)
    m.Equation(2.179*x[39] - 2.682*x[1] - 2.682*x[4] - 2.682*x[9] - 1.5999999999999999*x[38] + x[11]*x[1] + x[13]*x[4]
        + x[15]*x[9] <= 0)
    m.Equation(1.9060000000000001*x[38] - 2.134*x[1] - 2.134*x[4] - 2.134*x[9] + 1.5350000000000001*x[39] + x[12]*x[1]
        + x[14]*x[4] + x[16]*x[9] <= 0)
    m.Equation(1.4529999999999994*x[36] - 2.998*x[2] - 2.998*x[5] - 2.998*x[10] - 1.0990000000000002*x[37]
        + 1.8629999999999995*x[40] + x[11]*x[2] + x[13]*x[5] + x[15]*x[10] <= 0)
    m.Equation(0.7809999999999997*x[37] - 2.208*x[2] - 2.208*x[5] - 2.208*x[10] - 1.1690000000000003*x[36]
        + 1.4609999999999999*x[40] + x[12]*x[2] + x[14]*x[5] + x[16]*x[10] <= 0)
    m.Equation(x[17] - 18.825*x[41] <= 0)
    m.Equation(x[18] - 37.564*x[42] <= 0)
    m.Equation(x[19] - 35.739*x[43] <= 0)
    m.Equation(x[20] - 36.671*x[44] <= 0)
    m.Equation(x[21] - 29.72*x[45] <= 0)
    m.Equation(x[22] - 44.746*x[46] <= 0)
    m.Equation(x[23] - 39.449*x[47] <= 0)
    m.Equation(x[24] - 19.143*x[48] <= 0)
    m.Equation(x[25] - 33.925*x[49] <= 0)
    m.Equation(x[26] - 20.21*x[50] <= 0)
    m.Equation(x[27] - 33.11*x[51] <= 0)
    m.Equation(x[28] - 17.092*x[52] <= 0)
    m.Equation(x[29] - 32.598*x[53] <= 0)
    m.Equation(x[30] - 36.417*x[54] <= 0)
    m.Equation(x[31] - 25.023*x[55] <= 0)
    m.Equation(x[32] - 33.092*x[56] <= 0)
    m.Equation(x[33] - 24.375*x[57] <= 0)
    m.Equation(x[34] - 20.791*x[58] <= 0)
    m.Equation(x[0] - 28.91*x[59] <= 0)
    m.Equation(x[1] - 19.737*x[60] <= 0)
    m.Equation(x[2] - 23.354*x[61] <= 0)
    m.Equation(x[3] - 30.349*x[62] <= 0)
    m.Equation(x[4] - 28.36*x[63] <= 0)
    m.Equation(x[5] - 30.836*x[64] <= 0)
    m.Equation(x[6] - 24.77*x[65] <= 0)
    m.Equation(x[7] - 25.92*x[66] <= 0)
    m.Equation(x[8] - 66.723*x[67] <= 0)
    m.Equation(x[9] - 33.704*x[68] <= 0)
    m.Equation(x[10] - 69.859*x[69] <= 0)
    m.Equation(x[35] - 15.882*x[70] <= 0)
    m.Equation(x[36] - 21.715*x[71] <= 0)
    m.Equation(x[37] - 28.534*x[72] <= 0)
    m.Equation(x[38] - 15.7*x[73] <= 0)
    m.Equation(x[39] - 17.372*x[74] <= 0)
    m.Equation(x[40] - 24.001*x[75] <= 0)
    m.Equation(x[17] + x[18] + x[19] + x[35] <= 58.291)
    m.Equation(x[20] + x[21] + x[22] + x[36] <= 56.265)
    m.Equation(x[23] + x[24] + x[37] <= 10.001)
    m.Equation(x[25] + x[26] + x[27] <= 10.001)
    m.Equation(x[28] + x[29] + x[30] + x[38] <= 30.833)
    m.Equation(x[31] + x[32] <= 25.825)
    m.Equation(x[33] + x[34] + x[39] + x[40] <= 20.697)
    m.Equation(x[6] + x[35] <= 14.075)
    m.Equation(x[7] <= 10.001)
    m.Equation(x[0] + x[3] + x[8] <= 49.498)
    m.Equation(x[1] + x[4] + x[9] + x[38] + x[39] <= 48.804)
    m.Equation(x[2] + x[5] + x[10] + x[36] + x[37] + x[40] <= 87.702)
    m.Equation(x[17] - x[0] - x[1] - x[2] + x[20] + x[25] + x[28] == 0)
    m.Equation(x[18] - x[3] - x[4] - x[5] + x[21] + x[23] + x[26] + x[29] + x[31] + x[33] == 0)
    m.Equation(x[19] - x[6] - x[7] - x[8] - x[9] - x[10] + x[22] + x[24] + x[27] + x[30] + x[32] + x[34] == 0)
    m.Equation(x[17] + x[20] + x[25] + x[28] <= 11.962)
    m.Equation(x[18] + x[21] + x[23] + x[26] + x[29] + x[31] + x[33] <= 66.072)
    m.Equation(x[19] + x[22] + x[24] + x[27] + x[30] + x[32] + x[34] <= 99.406)
    m.Minimize(8.884*x[17] - 11.836*x[0] - 12.199*x[1] - 12.452*x[2] - 11.836*x[3] - 12.199*x[4] - 12.452*x[5]
        - 14.535*x[6] - 11.61*x[7] - 11.836*x[8] - 12.199*x[9] - 12.452*x[10] + 8.884*x[18] + 8.884*x[19]
        + 6.473*x[20] + 6.473*x[21] + 6.473*x[22] + 6.622*x[23] + 6.622*x[24] + 4.267*x[25] + 4.267*x[26]
        + 4.267*x[27] + 6.182*x[28] + 6.182*x[29] + 6.182*x[30] + 8.416*x[31] + 8.416*x[32] + 3.132*x[33]
        + 3.132*x[34] - 5.651*x[35] - 5.979*x[36] - 5.83*x[37] - 6.0169999999999995*x[38] - 9.067*x[39]
        - 9.32*x[40] + 12.699*x[41] + 4.876*x[42] + 22.149*x[43] + 9.171*x[44] + 23.834*x[45]
        + 14.914*x[46] + 20.471*x[47] + 24.881*x[48] + 20.948*x[49] + 15.321*x[50] + 21.913*x[51]
        + 15.117*x[52] + 10.891*x[53] + 11.878*x[54] + 21.324*x[55] + 21.906*x[56] + 12.71*x[57]
        + 20.99*x[58] + 4.686*x[59] + 13.234*x[60] + 6.641*x[61] + 23.608*x[62] + 24.178*x[63]
        + 7.02*x[64] + 13.367*x[65] + 14.983*x[66] + 22.294*x[67] + 9.43*x[68] + 7.078*x[69]
        + 20.696*x[70] + 23.086*x[71] + 3.81*x[72] + 7.048*x[73] + 22.054*x[74] + 21.919*x[75])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
