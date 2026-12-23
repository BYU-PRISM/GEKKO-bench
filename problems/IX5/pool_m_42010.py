"""pool_m_42010

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  124 variables (31 integer), 65 equations, 56 slacks
Model:        68 variables, 65 constraints (9 equalities), 260 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -1022.6818, optimal (SCIP on the source file)
Checked:      model equals the source; not solved in the time limit
Source:       pool_m_42010.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=22.053))
    x.append(m.Var(0, lb=0, ub=21.247))
    x.append(m.Var(0, lb=0, ub=27.817))
    x.append(m.Var(0, lb=0, ub=50.084))
    x.append(m.Var(0, lb=0, ub=19.535))
    x.append(m.Var(0, lb=0, ub=54.68))
    x.append(m.Var(0, lb=0, ub=44.193))
    x.append(m.Var(0, lb=0, ub=18.461))
    x.append(m.Var(0, lb=0, ub=21.043))
    x.append(m.Var(0, lb=0, ub=17.983))
    x.append(m.Var(0, lb=0, ub=55.514))
    x.append(m.Var(0, lb=0, ub=31.909))
    x.append(m.Var(2.5705, lb=0.657, ub=4.484))
    x.append(m.Var(3.021, lb=1.064, ub=4.978))
    x.append(m.Var(2.5705, lb=0.657, ub=4.484))
    x.append(m.Var(3.021, lb=1.064, ub=4.978))
    x.append(m.Var(2.5705, lb=0.657, ub=4.484))
    x.append(m.Var(3.021, lb=1.064, ub=4.978))
    x.append(m.Var(0, lb=0, ub=26.439))
    x.append(m.Var(0, lb=0, ub=25.261))
    x.append(m.Var(0, lb=0, ub=31.147))
    x.append(m.Var(0, lb=0, ub=32.292))
    x.append(m.Var(0, lb=0, ub=45.449))
    x.append(m.Var(0, lb=0, ub=38.406))
    x.append(m.Var(0, lb=0, ub=24.803))
    x.append(m.Var(0, lb=0, ub=33.31))
    x.append(m.Var(0, lb=0, ub=17.029))
    x.append(m.Var(0, lb=0, ub=23.719))
    x.append(m.Var(0, lb=0, ub=20.169))
    x.append(m.Var(0, lb=0, ub=15.206))
    x.append(m.Var(0, lb=0, ub=35.916))
    x.append(m.Var(0, lb=0, ub=26.521))
    x.append(m.Var(0, lb=0, ub=18.378))
    x.append(m.Var(0, lb=0, ub=22.396))
    x.append(m.Var(0, lb=0, ub=30.925))
    x.append(m.Var(0, lb=0, ub=28.411))
    x.append(m.Var(0, lb=0, ub=18.801))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(31)]
    m.Equation(4.484*x[18] + 2.242*x[25] + 0.709*x[29] - x[12]*(x[0] + x[1] + x[2] + x[3] + x[4]) == 0)
    m.Equation(1.064*x[18] + 3.98*x[25] + 2.094*x[29] - x[13]*(x[0] + x[1] + x[2] + x[3] + x[4]) == 0)
    m.Equation(4.484*x[19] + 1.002*x[22] + 2.859*x[24] + 2.242*x[26] + 0.657*x[28] - x[14]*(x[5] + x[6] + x[7] + x[8]) == 0)
    m.Equation(1.064*x[19] + 3.164*x[22] + 2.747*x[24] + 3.98*x[26] + 4.473*x[28] - x[15]*(x[5] + x[6] + x[7] + x[8]) == 0)
    m.Equation(4.484*x[20] + 2.846*x[21] + 1.002*x[23] + 2.242*x[27] - x[16]*(x[9] + x[10] + x[11]) == 0)
    m.Equation(1.064*x[20] + 4.978*x[21] + 3.164*x[23] + 3.98*x[27] - x[17]*(x[9] + x[10] + x[11]) == 0)
    m.Equation(1.4609999999999999*x[30] - 3.023*x[0] - 3.023*x[5] - 3.023*x[9] - 0.7810000000000001*x[31] + x[12]*x[0]
        + x[14]*x[5] + x[16]*x[9] <= 0)
    m.Equation(1.109*x[31] - 2.871*x[0] - 2.871*x[5] - 2.871*x[9] - 1.807*x[30] + x[13]*x[0] + x[15]*x[5] + x[17]*x[9] <= 0)
    m.Equation(x[12]*x[1] - 3.102*x[1] - 3.102*x[6] - 3.102*x[10] - 0.8599999999999999*x[32] + x[14]*x[6]
        + x[16]*x[10] <= 0)
    m.Equation(0.7599999999999998*x[32] - 3.22*x[1] - 3.22*x[6] - 3.22*x[10] + x[13]*x[1] + x[15]*x[6] + x[17]*x[10] <= 0)
    m.Equation(x[12]*x[2] - 0.756*x[2] - 0.04700000000000004*x[35] <= 0)
    m.Equation(x[13]*x[2] - 2.193*x[2] - 0.0990000000000002*x[35] <= 0)
    m.Equation(x[12]*x[3] - 2.422*x[3] - 2.422*x[7] - 1.7650000000000001*x[33] - 1.713*x[36] + x[14]*x[7] <= 0)
    m.Equation(1.5579999999999998*x[33] - 2.915*x[3] - 2.915*x[7] - 0.8210000000000002*x[36] + x[13]*x[3] + x[15]*x[7] <= 0)
    m.Equation(x[12]*x[4] - 3.434*x[4] - 3.434*x[8] - 3.434*x[11] - 2.777*x[34] + x[14]*x[8] + x[16]*x[11] <= 0)
    m.Equation(1.2079999999999997*x[34] - 3.265*x[4] - 3.265*x[8] - 3.265*x[11] + x[13]*x[4] + x[15]*x[8]
        + x[17]*x[11] <= 0)
    m.Equation(x[18] - 26.439*x[37] <= 0)
    m.Equation(x[19] - 25.261*x[38] <= 0)
    m.Equation(x[20] - 31.147*x[39] <= 0)
    m.Equation(x[21] - 32.292*x[40] <= 0)
    m.Equation(x[22] - 45.449*x[41] <= 0)
    m.Equation(x[23] - 38.406*x[42] <= 0)
    m.Equation(x[24] - 24.803*x[43] <= 0)
    m.Equation(x[25] - 33.31*x[44] <= 0)
    m.Equation(x[26] - 17.029*x[45] <= 0)
    m.Equation(x[27] - 23.719*x[46] <= 0)
    m.Equation(x[28] - 20.169*x[47] <= 0)
    m.Equation(x[29] - 15.206*x[48] <= 0)
    m.Equation(x[0] - 22.053*x[49] <= 0)
    m.Equation(x[1] - 21.247*x[50] <= 0)
    m.Equation(x[2] - 27.817*x[51] <= 0)
    m.Equation(x[3] - 50.084*x[52] <= 0)
    m.Equation(x[4] - 19.535*x[53] <= 0)
    m.Equation(x[5] - 54.68*x[54] <= 0)
    m.Equation(x[6] - 44.193*x[55] <= 0)
    m.Equation(x[7] - 18.461*x[56] <= 0)
    m.Equation(x[8] - 21.043*x[57] <= 0)
    m.Equation(x[9] - 17.983*x[58] <= 0)
    m.Equation(x[10] - 55.514*x[59] <= 0)
    m.Equation(x[11] - 31.909*x[60] <= 0)
    m.Equation(x[30] - 35.916*x[61] <= 0)
    m.Equation(x[31] - 26.521*x[62] <= 0)
    m.Equation(x[32] - 18.378*x[63] <= 0)
    m.Equation(x[33] - 22.396*x[64] <= 0)
    m.Equation(x[34] - 30.925*x[65] <= 0)
    m.Equation(x[35] - 28.411*x[66] <= 0)
    m.Equation(x[36] - 18.801*x[67] <= 0)
    m.Equation(x[18] + x[19] + x[20] + x[30] <= 79.223)
    m.Equation(x[21] <= 20.378)
    m.Equation(x[22] + x[23] <= 32.854)
    m.Equation(x[24] <= 17.59)
    m.Equation(x[25] + x[26] + x[27] + x[31] + x[32] <= 62.051)
    m.Equation(x[28] + x[33] + x[34] <= 13.921)
    m.Equation(x[29] + x[35] + x[36] <= 24.623)
    m.Equation(x[0] + x[5] + x[9] + x[30] + x[31] <= 85.558)
    m.Equation(x[1] + x[6] + x[10] + x[32] <= 98.286)
    m.Equation(x[2] + x[35] <= 10.542)
    m.Equation(x[3] + x[7] + x[33] + x[36] <= 67.647)
    m.Equation(x[4] + x[8] + x[11] + x[34] <= 19.761)
    m.Equation(x[18] - x[0] - x[1] - x[2] - x[3] - x[4] + x[25] + x[29] == 0)
    m.Equation(x[19] - x[5] - x[6] - x[7] - x[8] + x[22] + x[24] + x[26] + x[28] == 0)
    m.Equation(x[20] - x[9] - x[10] - x[11] + x[21] + x[23] + x[27] == 0)
    m.Equation(x[18] + x[25] + x[29] <= 42.354)
    m.Equation(x[19] + x[22] + x[24] + x[26] + x[28] <= 75.369)
    m.Equation(x[20] + x[21] + x[23] + x[27] <= 75.348)
    m.Minimize(5.875*x[18] - 11.129*x[0] - 10.348*x[1] - 14.687*x[2] - 11.079*x[3] - 10.318*x[4] - 11.129*x[5]
        - 10.348*x[6] - 11.079*x[7] - 10.318*x[8] - 11.129*x[9] - 10.348*x[10] - 10.318*x[11]
        + 5.875*x[19] + 5.875*x[20] + 4.088*x[21] + 7.216*x[22] + 7.216*x[23] + 5.419*x[24] + 5.234*x[25]
        + 5.234*x[26] + 5.234*x[27] + 6.221*x[28] + 8.515*x[29] - 5.254*x[30] - 5.895*x[31]
        - 5.114000000000001*x[32] - 4.8580000000000005*x[33] - 4.0969999999999995*x[34]
        - 6.171999999999999*x[35] - 2.564*x[36] + 6.304*x[37] + 22.782*x[38] + 21.687*x[39] + 15.959*x[40]
        + 16.284*x[41] + 4.345*x[42] + 17.196*x[43] + 19.127*x[44] + 19.283*x[45] + 13.193*x[46]
        + 18.387*x[47] + 16.331*x[48] + 14.715*x[49] + 22.112*x[50] + 20.768*x[51] + 20.646*x[52]
        + 21.53*x[53] + 2.224*x[54] + 16.269*x[55] + 22.477*x[56] + 19.384*x[57] + 19.548*x[58]
        + 6.86*x[59] + 10.075*x[60] + 14.708*x[61] + 22.376*x[62] + 7.806*x[63] + 9.661*x[64]
        + 19.915*x[65] + 19.415*x[66] + 15.713*x[67])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
