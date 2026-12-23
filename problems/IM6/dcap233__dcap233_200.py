"""dcap233__dcap233_200

Set:          IM6, SIPLIB, two-stage stochastic programs
Application:  dynamic capacity acquisition and assignment under uncertainty
Type:         MILP, minimize
Solver size:  51 variables (33 integer), 21 equations, 12 slacks
Model:        39 variables, 21 constraints (9 equalities), 108 linear or quadratic nonzeros
Features:     mixed binary
Reference:    1002.86738228, optimal (HiGHS 1.16.0 on the source file)
Checked:      model equals the source; same answer
Source:       dcap233__dcap233_200.mps.gz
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
    m.Equation(0.913625*x[12] - x[0] + 0.628611*x[15] + 0.764073*x[18] <= 0)
    m.Equation(1.33781*x[21] - x[0] - x[4] + 0.795495*x[24] + 1.161867*x[27] <= 0)
    m.Equation(1.478721*x[30] - x[0] - x[4] - x[8] + 0.570284*x[33] + 0.839165*x[36] <= 0)
    m.Equation(0.913625*x[13] - x[2] + 0.628611*x[16] + 0.764073*x[19] <= 0)
    m.Equation(1.33781*x[22] - x[2] - x[6] + 0.795495*x[25] + 1.161867*x[28] <= 0)
    m.Equation(1.478721*x[31] - x[2] - x[6] - x[10] + 0.570284*x[34] + 0.839165*x[37] <= 0)
    m.Equation(x[12] + x[13] + x[14] == 1)
    m.Equation(x[21] + x[22] + x[23] == 1)
    m.Equation(x[30] + x[31] + x[32] == 1)
    m.Equation(x[15] + x[16] + x[17] == 1)
    m.Equation(x[24] + x[25] + x[26] == 1)
    m.Equation(x[33] + x[34] + x[35] == 1)
    m.Equation(x[18] + x[19] + x[20] == 1)
    m.Equation(x[27] + x[28] + x[29] == 1)
    m.Equation(x[36] + x[37] + x[38] == 1)
    m.Minimize(9.785539*x[0] + 32.156798*x[1] + 5.651372*x[2] + 28.9572*x[3] + 5.81891*x[4] + 46.675333*x[5]
        + 9.788008*x[6] + 25.639374*x[7] + 5.15908*x[8] + 41.432168*x[9] + 8.354276*x[10]
        + 44.186084*x[11] + 6.347467*x[12] + 5.372922*x[13] + 909.629111*x[14] + 8.599846*x[15]
        + 6.324232*x[16] + 790.134124*x[17] + 8.176455*x[18] + 7.007708*x[19] + 911.730274*x[20]
        + 9.374383*x[21] + 6.028372*x[22] + 636.881749*x[23] + 5.860265*x[24] + 5.552836*x[25]
        + 885.265434*x[26] + 5.85351*x[27] + 5.941173*x[28] + 799.772761*x[29] + 7.775249*x[30]
        + 9.559324*x[31] + 517.308309*x[32] + 9.022701*x[33] + 8.108543*x[34] + 901.618677*x[35]
        + 9.808754*x[36] + 7.477164*x[37] + 741.131727*x[38])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
