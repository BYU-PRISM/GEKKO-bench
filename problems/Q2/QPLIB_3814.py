"""QPLIB_3814

Set:          Q2, QPLIB
Application:  quadratic program submitted to QPLIB; application not documented by the source
Type:         MINLP, minimize
Solver size:  50 variables (2 integer), 41 equations, 2 slacks
Model:        48 variables, 41 constraints (39 equalities), 188 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    0.6259674725, best known (QPLIB qplib.solu)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       QPLIB_3814.qplib
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=300) for _ in range(2)]
    x += [m.Var(0.85, lb=0.85, ub=1) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=100) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=1) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=300) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=300) for _ in range(14)]
    x += [m.Var(0, lb=0, ub=1) for _ in range(12)]
    m.Equation(x[18] + x[19] + x[20] + x[21] == 300)
    m.Equation(x[22] - x[23] - x[24] == 0)
    m.Equation(x[25] - x[26] - x[27] - x[28] == 0)
    m.Equation(x[29] - x[30] - x[31] - x[32] == 0)
    m.Equation(x[33] - x[34] - x[35] == 0)
    m.Equation(x[36] + x[37] == 1)
    m.Equation(x[38] + x[39] + x[40] == 1)
    m.Equation(x[41] + x[42] + x[43] == 1)
    m.Equation(x[44] + x[45] == 1)
    m.Equation(x[14] + x[15] + x[46] == 1)
    m.Equation(x[16] + x[17] + x[47] == 1)
    m.Equation(x[0] - 300*x[6] <= 0)
    m.Equation(x[1] - 300*x[7] <= 0)
    m.Equation(x[8] - 0.3333333333*x[18] - x[30]*x[41] == 0)
    m.Equation(x[9] - 0.3333333333*x[18] - x[30]*x[42] == 0)
    m.Equation(x[10] - 0.3333333333*x[18] - x[30]*x[43] == 0)
    m.Equation(x[11] - 0.3333333333*x[19] - x[26]*x[38] == 0)
    m.Equation(x[12] - 0.3333333333*x[19] - x[26]*x[39] == 0)
    m.Equation(x[13] - 0.3333333333*x[19] - x[26]*x[40] == 0)
    m.Equation(x[8] - x[22]*x[36] - x[25]*x[38] == 0)
    m.Equation(x[9] - x[22]*x[37] - x[25]*x[39] == 0)
    m.Equation(x[10] - x[25]*x[40] == 0)
    m.Equation(x[11] - x[29]*x[41] == 0)
    m.Equation(x[12] - x[29]*x[42] - x[33]*x[44] == 0)
    m.Equation(x[13] - x[29]*x[43] - x[33]*x[45] == 0)
    m.Equation(0.3333333333*x[20] + x[23]*x[36] + x[27]*x[38] + x[31]*x[41] == 80)
    m.Equation(0.3333333333*x[20] + x[23]*x[37] + x[27]*x[39] + x[31]*x[42] + x[34]*x[44] == 30)
    m.Equation(0.3333333333*x[20] + x[27]*x[40] + x[31]*x[43] + x[34]*x[45] == 20)
    m.Equation(0.3333333333*x[21] + x[24]*x[36] + x[28]*x[38] + x[32]*x[41] == 20)
    m.Equation(0.3333333333*x[21] + x[24]*x[37] + x[28]*x[39] + x[32]*x[42] + x[35]*x[44] == 70)
    m.Equation(0.3333333333*x[21] + x[28]*x[40] + x[32]*x[43] + x[35]*x[45] == 80)
    m.Equation(x[0]*x[14] - x[8] == 0)
    m.Equation(x[0]*x[15] - x[9] == 0)
    m.Equation(x[0]*x[46] - x[10] == 0)
    m.Equation(x[1]*x[16] - x[11] == 0)
    m.Equation(x[1]*x[17] - x[12] == 0)
    m.Equation(x[1]*x[47] - x[13] == 0)
    m.Equation(x[2]*x[8] - x[22]*x[36] == 0)
    m.Equation(x[3]*x[9] - x[25]*x[39] == 0)
    m.Equation(x[4]*x[12] - x[29]*x[42] == 0)
    m.Equation(x[5]*x[13] - x[33]*x[45] == 0)
    m.Minimize(0.23947*x[6] - 0.0139904*x[0] - 0.0661588*x[1] + 0.75835*x[7] + 0.0093514*x[0]*x[2]
        + 0.0077308*x[0]*x[3] - 0.0005719*x[0]*x[14] + 0.0042656*x[0]*x[15] + 0.0338147*x[1]*x[4]
        + 0.0373349*x[1]*x[5] + 0.0016371*x[1]*x[16] + 0.0288996*x[1]*x[17])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
