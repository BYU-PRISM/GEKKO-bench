"""tltr

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MINLP, minimize
Solver size:  103 variables (48 integer), 55 equations, 54 slacks
Model:        49 variables, 55 constraints (1 equalities), 229 linear or quadratic nonzeros
Features:     nonconvex; mixed binary and integer; quadratic constraints
Checked:      model equals the source; not solved in the time limit
Source:       tltr.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(27)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x += [m.Var(0, lb=0, ub=100, integer=integer) for _ in range(9)]
    x.append(m.Var(0))
    m.Equation(x[48] - 35*x[1] - 35*x[2] - 6.53333333333333*x[30] - 6.53333333333333*x[31] - 6.7375*x[32]
        - 6.53333333333333*x[33] - 6.53333333333333*x[34] - 6.7375*x[35] - 6.53333333333333*x[36]
        - 6.53333333333333*x[37] - 6.7375*x[38] == 0)
    m.Equation(x[3]*x[39] + x[6]*x[42] + x[9]*x[45] + x[4]*x[40] + x[7]*x[43] + x[10]*x[46] + x[5]*x[41] + x[8]*x[44]
        + x[11]*x[47] >= 9)
    m.Equation(x[12]*x[39] + x[15]*x[42] + x[18]*x[45] + x[13]*x[40] + x[16]*x[43] + x[19]*x[46] + x[14]*x[41]
        + x[17]*x[44] + x[20]*x[47] >= 15)
    m.Equation(x[21]*x[39] + x[24]*x[42] + x[27]*x[45] + x[22]*x[40] + x[25]*x[43] + x[28]*x[46] + x[23]*x[41]
        + x[26]*x[44] + x[29]*x[47] >= 80)
    m.Equation(12*x[3] + 24*x[12] + 36*x[21] - 48*x[30] <= 0)
    m.Equation(12*x[4] + 24*x[13] + 36*x[22] - 48*x[31] <= 0)
    m.Equation(12*x[5] + 24*x[14] + 36*x[23] - 62*x[32] <= 0)
    m.Equation(12*x[6] + 24*x[15] + 36*x[24] - 48*x[33] <= 0)
    m.Equation(12*x[7] + 24*x[16] + 36*x[25] - 48*x[34] <= 0)
    m.Equation(12*x[8] + 24*x[17] + 36*x[26] - 62*x[35] <= 0)
    m.Equation(12*x[9] + 24*x[18] + 36*x[27] - 48*x[36] <= 0)
    m.Equation(12*x[10] + 24*x[19] + 36*x[28] - 48*x[37] <= 0)
    m.Equation(12*x[11] + 24*x[20] + 36*x[29] - 62*x[38] <= 0)
    m.Equation(x[30] - x[3] - x[12] - x[21] <= 0)
    m.Equation(x[31] - x[4] - x[13] - x[22] <= 0)
    m.Equation(x[32] - x[5] - x[14] - x[23] <= 0)
    m.Equation(x[33] - x[6] - x[15] - x[24] <= 0)
    m.Equation(x[34] - x[7] - x[16] - x[25] <= 0)
    m.Equation(x[35] - x[8] - x[17] - x[26] <= 0)
    m.Equation(x[36] - x[9] - x[18] - x[27] <= 0)
    m.Equation(x[37] - x[10] - x[19] - x[28] <= 0)
    m.Equation(x[38] - x[11] - x[20] - x[29] <= 0)
    m.Equation(x[39] - 72*x[30] <= 0)
    m.Equation(x[40] - 182*x[31] <= 0)
    m.Equation(x[41] - 182*x[32] <= 0)
    m.Equation(x[42] - 72*x[33] <= 0)
    m.Equation(x[43] - 182*x[34] <= 0)
    m.Equation(x[44] - 182*x[35] <= 0)
    m.Equation(x[45] - 72*x[36] <= 0)
    m.Equation(x[46] - 182*x[37] <= 0)
    m.Equation(x[47] - 182*x[38] <= 0)
    m.Equation(x[3] + x[12] + x[21] - 5*x[30] <= 0)
    m.Equation(x[4] + x[13] + x[22] - 5*x[31] <= 0)
    m.Equation(x[5] + x[14] + x[23] - 5*x[32] <= 0)
    m.Equation(x[6] + x[15] + x[24] - 5*x[33] <= 0)
    m.Equation(x[7] + x[16] + x[25] - 5*x[34] <= 0)
    m.Equation(x[8] + x[17] + x[26] - 5*x[35] <= 0)
    m.Equation(x[9] + x[18] + x[27] - 5*x[36] <= 0)
    m.Equation(x[10] + x[19] + x[28] - 5*x[37] <= 0)
    m.Equation(x[11] + x[20] + x[29] - 5*x[38] <= 0)
    m.Equation(7*x[39] - 500*x[0] + 7*x[42] + 7*x[45] <= 0)
    m.Equation(7*x[40] - 1270*x[1] + 7*x[43] + 7*x[46] <= 0)
    m.Equation(7*x[41] - 1270*x[2] + 7*x[44] + 7*x[47] <= 0)
    m.Equation(x[33] - x[30] <= 0)
    m.Equation(x[34] - x[31] <= 0)
    m.Equation(x[35] - x[32] <= 0)
    m.Equation(x[36] - x[33] <= 0)
    m.Equation(x[37] - x[34] <= 0)
    m.Equation(x[38] - x[35] <= 0)
    m.Equation(x[42] - x[39] <= 0)
    m.Equation(x[43] - x[40] <= 0)
    m.Equation(x[44] - x[41] <= 0)
    m.Equation(x[45] - x[42] <= 0)
    m.Equation(x[46] - x[43] <= 0)
    m.Equation(x[47] - x[44] <= 0)
    m.Minimize(x[48])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
