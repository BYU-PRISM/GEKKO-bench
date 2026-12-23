"""dcap233__dcap233_500

Set:          IM6, SIPLIB, two-stage stochastic programs
Application:  dynamic capacity acquisition and assignment under uncertainty
Type:         MILP, minimize
Solver size:  51 variables (33 integer), 21 equations, 12 slacks
Model:        39 variables, 21 constraints (9 equalities), 108 linear or quadratic nonzeros
Features:     mixed binary
Reference:    1722.01631257, optimal (HiGHS 1.16.0 on the source file)
Checked:      model equals the source; same answer
Source:       dcap233__dcap233_500.mps.gz
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(28)]
    m.Equation(x[0] - x[1] <= 0)
    m.Equation(x[4] - x[5] <= 0)
    m.Equation(x[8] - x[9] <= 0)
    m.Equation(x[2] - x[3] <= 0)
    m.Equation(x[6] - x[7] <= 0)
    m.Equation(x[10] - x[11] <= 0)
    m.Equation(1.217868*x[12] - x[0] + 1.134312*x[15] + 0.710783*x[18] <= 0)
    m.Equation(1.024004*x[21] - x[0] - x[4] + 0.881326*x[24] + 0.760836*x[27] <= 0)
    m.Equation(0.977691*x[30] - x[0] - x[4] - x[8] + 1.14417*x[33] + 1.459255*x[36] <= 0)
    m.Equation(1.217868*x[13] - x[2] + 1.134312*x[16] + 0.710783*x[19] <= 0)
    m.Equation(1.024004*x[22] - x[2] - x[6] + 0.881326*x[25] + 0.760836*x[28] <= 0)
    m.Equation(0.977691*x[31] - x[2] - x[6] - x[10] + 1.14417*x[34] + 1.459255*x[37] <= 0)
    m.Equation(x[12] + x[13] + x[14] == 1)
    m.Equation(x[21] + x[22] + x[23] == 1)
    m.Equation(x[30] + x[31] + x[32] == 1)
    m.Equation(x[15] + x[16] + x[17] == 1)
    m.Equation(x[24] + x[25] + x[26] == 1)
    m.Equation(x[33] + x[34] + x[35] == 1)
    m.Equation(x[18] + x[19] + x[20] == 1)
    m.Equation(x[27] + x[28] + x[29] == 1)
    m.Equation(x[36] + x[37] + x[38] == 1)
    m.Minimize(6.678247*x[0] + 15.129588*x[1] + 7.063275*x[2] + 20.848216*x[3] + 5.950483*x[4] + 16.195704*x[5]
        + 8.20249*x[6] + 29.240197*x[7] + 5.811438*x[8] + 41.421853*x[9] + 7.986363*x[10]
        + 47.929213*x[11] + 6.293845*x[12] + 6.77769*x[13] + 668.504049*x[14] + 5.180998*x[15]
        + 5.864899*x[16] + 884.927123*x[17] + 6.935573*x[18] + 9.545725*x[19] + 998.044486*x[20]
        + 9.10094*x[21] + 7.943947*x[22] + 784.068323*x[23] + 6.454907*x[24] + 7.273389*x[25]
        + 817.088742*x[26] + 9.819834*x[27] + 8.753658*x[28] + 938.79618*x[29] + 5.530472*x[30]
        + 5.127671*x[31] + 856.502638*x[32] + 6.416155*x[33] + 7.80505*x[34] + 837.476375*x[35]
        + 9.241739*x[36] + 7.549016*x[37] + 926.104279*x[38])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
