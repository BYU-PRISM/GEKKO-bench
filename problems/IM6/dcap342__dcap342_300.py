"""dcap342__dcap342_300

Set:          IM6, SIPLIB, two-stage stochastic programs
Application:  dynamic capacity acquisition and assignment under uncertainty
Type:         MILP, minimize
Solver size:  56 variables (38 integer), 20 equations, 12 slacks
Model:        44 variables, 20 constraints (8 equalities), 121 linear or quadratic nonzeros
Features:     mixed binary
Reference:    2842.46028796, optimal (HiGHS 1.16.0 on the source file)
Checked:      model equals the source; same answer
Source:       dcap342__dcap342_300.mps.gz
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
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(33)]
    m.Equation(x[0] - x[1] <= 0)
    m.Equation(x[6] - x[7] <= 0)
    m.Equation(x[2] - x[3] <= 0)
    m.Equation(x[8] - x[9] <= 0)
    m.Equation(x[4] - x[5] <= 0)
    m.Equation(x[10] - x[11] <= 0)
    m.Equation(1.28372*x[12] - x[0] + 0.553269*x[16] + 1.363443*x[20] + 1.103901*x[24] <= 0)
    m.Equation(0.688201*x[28] - x[0] - x[6] + 1.020329*x[32] + 1.019109*x[36] + 0.502249*x[40] <= 0)
    m.Equation(1.28372*x[13] - x[2] + 0.553269*x[17] + 1.363443*x[21] + 1.103901*x[25] <= 0)
    m.Equation(0.688201*x[29] - x[2] - x[8] + 1.020329*x[33] + 1.019109*x[37] + 0.502249*x[41] <= 0)
    m.Equation(1.28372*x[14] - x[4] + 0.553269*x[18] + 1.363443*x[22] + 1.103901*x[26] <= 0)
    m.Equation(0.688201*x[30] - x[4] - x[10] + 1.020329*x[34] + 1.019109*x[38] + 0.502249*x[42] <= 0)
    m.Equation(x[12] + x[13] + x[14] + x[15] == 1)
    m.Equation(x[28] + x[29] + x[30] + x[31] == 1)
    m.Equation(x[16] + x[17] + x[18] + x[19] == 1)
    m.Equation(x[32] + x[33] + x[34] + x[35] == 1)
    m.Equation(x[20] + x[21] + x[22] + x[23] == 1)
    m.Equation(x[36] + x[37] + x[38] + x[39] == 1)
    m.Equation(x[24] + x[25] + x[26] + x[27] == 1)
    m.Equation(x[40] + x[41] + x[42] + x[43] == 1)
    m.Minimize(8.485255*x[0] + 23.831796*x[1] + 8.26924*x[2] + 45.943689*x[3] + 8.375323*x[4] + 11.697047*x[5]
        + 8.984589*x[6] + 10.771692*x[7] + 5.679603*x[8] + 10.80112*x[9] + 6.907533*x[10] + 38.03386*x[11]
        + 9.330004*x[12] + 9.724385*x[13] + 9.768454*x[14] + 886.119862*x[15] + 8.620467*x[16]
        + 5.772496*x[17] + 8.027491*x[18] + 728.326047*x[19] + 8.541607*x[20] + 9.170097*x[21]
        + 5.024941*x[22] + 957.364292*x[23] + 6.935288*x[24] + 9.762764*x[25] + 8.907913*x[26]
        + 850.786227*x[27] + 6.296015*x[28] + 8.860358*x[29] + 7.80849*x[30] + 906.63326*x[31]
        + 9.952905*x[32] + 8.359752*x[33] + 8.632192*x[34] + 667.051856*x[35] + 6.684276*x[36]
        + 8.583218*x[37] + 9.522662*x[38] + 952.171274*x[39] + 6.69192*x[40] + 5.51712*x[41]
        + 8.410413*x[42] + 524.414268*x[43])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
