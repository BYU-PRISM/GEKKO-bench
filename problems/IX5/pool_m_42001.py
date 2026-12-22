"""pool_m_42001

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  100 variables (23 integer), 57 equations, 48 slacks
Model:        52 variables, 57 constraints (9 equalities), 193 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -663.791541791, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_m_42001.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=68.375))
    x.append(m.Var(0, lb=0, ub=71.327))
    x.append(m.Var(0, lb=0, ub=33.049))
    x.append(m.Var(0, lb=0, ub=43.928))
    x.append(m.Var(0, lb=0, ub=25.574))
    x.append(m.Var(0, lb=0, ub=15.44))
    x.append(m.Var(0, lb=0, ub=35.298))
    x.append(m.Var(0, lb=0, ub=34.531))
    x.append(m.Var(0, lb=0, ub=20.736))
    x.append(m.Var(3.3375, lb=1.686, ub=4.989))
    x.append(m.Var(2.245, lb=0.754, ub=3.736))
    x.append(m.Var(3.3375, lb=1.686, ub=4.989))
    x.append(m.Var(2.245, lb=0.754, ub=3.736))
    x.append(m.Var(3.3375, lb=1.686, ub=4.989))
    x.append(m.Var(2.245, lb=0.754, ub=3.736))
    x.append(m.Var(0, lb=0, ub=32.036))
    x.append(m.Var(0, lb=0, ub=36.108))
    x.append(m.Var(0, lb=0, ub=32.913))
    x.append(m.Var(0, lb=0, ub=40.573))
    x.append(m.Var(0, lb=0, ub=20.31))
    x.append(m.Var(0, lb=0, ub=29.775))
    x.append(m.Var(0, lb=0, ub=27.495))
    x.append(m.Var(0, lb=0, ub=17.962))
    x.append(m.Var(0, lb=0, ub=30.811))
    x.append(m.Var(0, lb=0, ub=31.491))
    x.append(m.Var(0, lb=0, ub=24.401))
    x.append(m.Var(0, lb=0, ub=31.209))
    x.append(m.Var(0, lb=0, ub=32.27))
    x.append(m.Var(0, lb=0, ub=33.423))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(23)]
    m.Equation(1.686*x[15] + 2.195*x[16] + 4.989*x[18] + 4.69*x[20] + 2.934*x[22] - x[9]*(x[0] + x[1]) == 0)
    m.Equation(1.343*x[15] + 0.754*x[16] + 3.736*x[18] + 2.584*x[20] + 2.825*x[22] - x[10]*(x[0] + x[1]) == 0)
    m.Equation(2.195*x[17] + 3.794*x[21] - x[11]*(x[2] + x[3] + x[4]) == 0)
    m.Equation(0.754*x[17] + 3.15*x[21] - x[12]*(x[2] + x[3] + x[4]) == 0)
    m.Equation(4.989*x[19] + 2.746*x[23] - x[13]*(x[5] + x[6] + x[7] + x[8]) == 0)
    m.Equation(3.736*x[19] + 2.335*x[23] - x[14]*(x[5] + x[6] + x[7] + x[8]) == 0)
    m.Equation(x[13]*x[5] - 3.022*x[5] - 0.2759999999999998*x[28] <= 0)
    m.Equation(x[14]*x[5] - 2.429*x[5] - 0.09399999999999986*x[28] <= 0)
    m.Equation(x[13]*x[6] - 5.493*x[6] - 0.5040000000000004*x[25] <= 0)
    m.Equation(x[14]*x[6] - 4.049*x[6] - 0.31300000000000017*x[25] <= 0)
    m.Equation(1.2500000000000004*x[26] - 3.44*x[0] - 3.44*x[2] - 1.754*x[24] + x[9]*x[0] + x[11]*x[2] <= 0)
    m.Equation(0.46399999999999997*x[26] - 2.12*x[0] - 2.12*x[2] - 0.7770000000000001*x[24] + x[10]*x[0] + x[12]*x[2] <= 0)
    m.Equation(x[11]*x[3] - 3.384*x[3] - 3.384*x[7] + x[13]*x[7] <= 0)
    m.Equation(x[12]*x[3] - 2.213*x[3] - 2.213*x[7] + x[14]*x[7] <= 0)
    m.Equation(1.2500000000000004*x[27] - 3.44*x[1] - 3.44*x[4] - 3.44*x[8] + x[9]*x[1] + x[11]*x[4] + x[13]*x[8] <= 0)
    m.Equation(0.3530000000000002*x[27] - 2.231*x[1] - 2.231*x[4] - 2.231*x[8] + x[10]*x[1] + x[12]*x[4] + x[14]*x[8] <= 0)
    m.Equation(x[15] - 32.036*x[29] <= 0)
    m.Equation(x[16] - 36.108*x[30] <= 0)
    m.Equation(x[17] - 32.913*x[31] <= 0)
    m.Equation(x[18] - 40.573*x[32] <= 0)
    m.Equation(x[19] - 20.31*x[33] <= 0)
    m.Equation(x[20] - 29.775*x[34] <= 0)
    m.Equation(x[21] - 27.495*x[35] <= 0)
    m.Equation(x[22] - 17.962*x[36] <= 0)
    m.Equation(x[23] - 30.811*x[37] <= 0)
    m.Equation(x[0] - 68.375*x[38] <= 0)
    m.Equation(x[1] - 71.327*x[39] <= 0)
    m.Equation(x[2] - 33.049*x[40] <= 0)
    m.Equation(x[3] - 43.928*x[41] <= 0)
    m.Equation(x[4] - 25.574*x[42] <= 0)
    m.Equation(x[5] - 15.44*x[43] <= 0)
    m.Equation(x[6] - 35.298*x[44] <= 0)
    m.Equation(x[7] - 34.531*x[45] <= 0)
    m.Equation(x[8] - 20.736*x[46] <= 0)
    m.Equation(x[24] - 31.491*x[47] <= 0)
    m.Equation(x[25] - 24.401*x[48] <= 0)
    m.Equation(x[26] - 31.209*x[49] <= 0)
    m.Equation(x[27] - 32.27*x[50] <= 0)
    m.Equation(x[28] - 33.423*x[51] <= 0)
    m.Equation(x[15] + x[24] <= 39.499)
    m.Equation(x[16] + x[17] <= 55.672)
    m.Equation(x[18] + x[19] + x[25] <= 46.689)
    m.Equation(x[20] + x[26] + x[27] <= 12.563)
    m.Equation(x[21] <= 10.001)
    m.Equation(x[22] <= 10.001)
    m.Equation(x[23] + x[28] <= 17.322)
    m.Equation(x[5] + x[28] <= 10.922)
    m.Equation(x[6] + x[25] <= 10.001)
    m.Equation(x[0] + x[2] + x[24] + x[26] <= 48.473)
    m.Equation(x[3] + x[7] <= 48.69)
    m.Equation(x[1] + x[4] + x[8] + x[27] <= 59.867)
    m.Equation(x[15] - x[0] - x[1] + x[16] + x[18] + x[20] + x[22] == 0)
    m.Equation(x[17] - x[2] - x[3] - x[4] + x[21] == 0)
    m.Equation(x[19] - x[5] - x[6] - x[7] - x[8] + x[23] == 0)
    m.Equation(x[15] + x[16] + x[18] + x[20] + x[22] <= 105.972)
    m.Equation(x[17] + x[21] <= 29.864)
    m.Equation(x[19] + x[23] <= 15.417)
    m.Minimize(8.341*x[15] - 10.511*x[0] - 11.186*x[1] - 10.511*x[2] - 11.998*x[3] - 11.186*x[4] - 11.715*x[5]
        - 7.193*x[6] - 11.998*x[7] - 11.186*x[8] + 7.877*x[16] + 7.877*x[17] + 3.11*x[18] + 3.11*x[19]
        + 4.761*x[20] + 5.149*x[21] + 5.57*x[22] + 5.984*x[23] - 2.17*x[24] - 4.083*x[25]
        - 5.749999999999999*x[26] - 6.425*x[27] - 5.731*x[28] + 15.061*x[29] + 9.142*x[30] + 17.316*x[31]
        + 19.4*x[32] + 19.483*x[33] + 22.816*x[34] + 4.33*x[35] + 22.29*x[36] + 23.732*x[37]
        + 23.125*x[38] + 19.272*x[39] + 6.167*x[40] + 23.312*x[41] + 4.323*x[42] + 2.961*x[43]
        + 14.81*x[44] + 8.529*x[45] + 3.394*x[46] + 16.36*x[47] + 5.159*x[48] + 10.284*x[49] + 2.065*x[50]
        + 20.816*x[51])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
