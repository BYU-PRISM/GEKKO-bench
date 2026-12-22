"""dcap332__dcap332_200

Set:          IM6, SIPLIB, two-stage stochastic programs
Application:  dynamic capacity acquisition and assignment under uncertainty
Type:         MILP, minimize
Solver size:  48 variables (30 integer), 18 equations, 12 slacks
Model:        36 variables, 18 constraints (6 equalities), 99 linear or quadratic nonzeros
Features:     mixed binary
Reference:    735.294548056, optimal (HiGHS 1.16.0 on the source file)
Checked:      model equals the source; same answer
Source:       dcap332__dcap332_200.mps.gz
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
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(25)]
    m.Equation(x[0] - x[1] <= 0)
    m.Equation(x[6] - x[7] <= 0)
    m.Equation(x[2] - x[3] <= 0)
    m.Equation(x[8] - x[9] <= 0)
    m.Equation(x[4] - x[5] <= 0)
    m.Equation(x[10] - x[11] <= 0)
    m.Equation(0.714075*x[12] - x[0] + 0.817959*x[16] + 1.076958*x[20] <= 0)
    m.Equation(0.613714*x[24] - x[0] - x[6] + 1.401563*x[28] + 1.296474*x[32] <= 0)
    m.Equation(0.714075*x[13] - x[2] + 0.817959*x[17] + 1.076958*x[21] <= 0)
    m.Equation(0.613714*x[25] - x[2] - x[8] + 1.401563*x[29] + 1.296474*x[33] <= 0)
    m.Equation(0.714075*x[14] - x[4] + 0.817959*x[18] + 1.076958*x[22] <= 0)
    m.Equation(0.613714*x[26] - x[4] - x[10] + 1.401563*x[30] + 1.296474*x[34] <= 0)
    m.Equation(x[12] + x[13] + x[14] + x[15] == 1)
    m.Equation(x[24] + x[25] + x[26] + x[27] == 1)
    m.Equation(x[16] + x[17] + x[18] + x[19] == 1)
    m.Equation(x[28] + x[29] + x[30] + x[31] == 1)
    m.Equation(x[20] + x[21] + x[22] + x[23] == 1)
    m.Equation(x[32] + x[33] + x[34] + x[35] == 1)
    m.Minimize(5.553886*x[0] + 23.200385*x[1] + 6.137426*x[2] + 47.482267*x[3] + 5.315542*x[4] + 22.203286*x[5]
        + 9.373253*x[6] + 20.313849*x[7] + 6.893359*x[8] + 44.499096*x[9] + 9.770476*x[10]
        + 15.26257*x[11] + 9.472138*x[12] + 8.316618*x[13] + 8.101738*x[14] + 511.655177*x[15]
        + 9.585488*x[16] + 6.489206*x[17] + 9.0045*x[18] + 715.453564*x[19] + 6.104206*x[20]
        + 5.481662*x[21] + 6.215018*x[22] + 587.273694*x[23] + 7.474778*x[24] + 8.234292*x[25]
        + 8.689064*x[26] + 819.520144*x[27] + 9.986923*x[28] + 7.524313*x[29] + 9.793559*x[30]
        + 852.498411*x[31] + 8.760889*x[32] + 6.116815*x[33] + 9.907878*x[34] + 840.316095*x[35])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
