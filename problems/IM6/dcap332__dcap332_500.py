"""dcap332__dcap332_500

Set:          IM6, SIPLIB, two-stage stochastic programs
Application:  dynamic capacity acquisition and assignment under uncertainty
Type:         MILP, minimize
Solver size:  48 variables (30 integer), 18 equations, 12 slacks
Model:        36 variables, 18 constraints (6 equalities), 99 linear or quadratic nonzeros
Features:     mixed binary
Reference:    149.052538989, optimal (HiGHS 1.16.0 on the source file)
Checked:      model equals the source; same answer
Source:       dcap332__dcap332_500.mps.gz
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
    m.Equation(0.580873*x[12] - x[0] + 0.805069*x[16] + 0.610714*x[20] <= 0)
    m.Equation(0.853653*x[24] - x[0] - x[6] + 1.061272*x[28] + 1.432666*x[32] <= 0)
    m.Equation(0.580873*x[13] - x[2] + 0.805069*x[17] + 0.610714*x[21] <= 0)
    m.Equation(0.853653*x[25] - x[2] - x[8] + 1.061272*x[29] + 1.432666*x[33] <= 0)
    m.Equation(0.580873*x[14] - x[4] + 0.805069*x[18] + 0.610714*x[22] <= 0)
    m.Equation(0.853653*x[26] - x[4] - x[10] + 1.061272*x[30] + 1.432666*x[34] <= 0)
    m.Equation(x[12] + x[13] + x[14] + x[15] == 1)
    m.Equation(x[24] + x[25] + x[26] + x[27] == 1)
    m.Equation(x[16] + x[17] + x[18] + x[19] == 1)
    m.Equation(x[28] + x[29] + x[30] + x[31] == 1)
    m.Equation(x[20] + x[21] + x[22] + x[23] == 1)
    m.Equation(x[32] + x[33] + x[34] + x[35] == 1)
    m.Minimize(8.731779*x[0] + 23.767431*x[1] + 9.457755*x[2] + 12.331971*x[3] + 6.185324*x[4] + 24.039936*x[5]
        + 5.579023*x[6] + 10.334814*x[7] + 8.145067*x[8] + 14.124244*x[9] + 7.977271*x[10]
        + 16.977208*x[11] + 5.955776*x[12] + 5.821552*x[13] + 5.219942*x[14] + 920.139223*x[15]
        + 6.263516*x[16] + 7.134903*x[17] + 6.822905*x[18] + 996.481377*x[19] + 6.199881*x[20]
        + 8.881237*x[21] + 8.468215*x[22] + 863.863507*x[23] + 5.224279*x[24] + 5.169882*x[25]
        + 9.601478*x[26] + 537.904266*x[27] + 6.195326*x[28] + 5.375777*x[29] + 7.950449*x[30]
        + 507.225469*x[31] + 9.593196*x[32] + 9.135671*x[33] + 6.124493*x[34] + 600.991617*x[35])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
