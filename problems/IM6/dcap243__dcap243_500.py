"""dcap243__dcap243_500

Set:          IM6, SIPLIB, two-stage stochastic programs
Application:  dynamic capacity acquisition and assignment under uncertainty
Type:         MILP, minimize
Solver size:  60 variables (42 integer), 24 equations, 12 slacks
Model:        48 variables, 24 constraints (12 equalities), 132 linear or quadratic nonzeros
Features:     mixed binary
Reference:    1914.34567693, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       dcap243__dcap243_500.mps.gz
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
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(37)]
    m.Equation(x[0] - x[1] <= 0)
    m.Equation(x[4] - x[5] <= 0)
    m.Equation(x[8] - x[9] <= 0)
    m.Equation(x[2] - x[3] <= 0)
    m.Equation(x[6] - x[7] <= 0)
    m.Equation(x[10] - x[11] <= 0)
    m.Equation(0.612427*x[12] - x[0] + 1.464104*x[15] + 0.756576*x[18] + 1.291367*x[21] <= 0)
    m.Equation(1.243256*x[24] - x[0] - x[4] + 0.894596*x[27] + 0.619846*x[30] + 1.206282*x[33] <= 0)
    m.Equation(1.466795*x[36] - x[0] - x[4] - x[8] + 1.36813*x[39] + 0.531458*x[42] + 0.57259*x[45] <= 0)
    m.Equation(0.612427*x[13] - x[2] + 1.464104*x[16] + 0.756576*x[19] + 1.291367*x[22] <= 0)
    m.Equation(1.243256*x[25] - x[2] - x[6] + 0.894596*x[28] + 0.619846*x[31] + 1.206282*x[34] <= 0)
    m.Equation(1.466795*x[37] - x[2] - x[6] - x[10] + 1.36813*x[40] + 0.531458*x[43] + 0.57259*x[46] <= 0)
    m.Equation(x[12] + x[13] + x[14] == 1)
    m.Equation(x[24] + x[25] + x[26] == 1)
    m.Equation(x[36] + x[37] + x[38] == 1)
    m.Equation(x[15] + x[16] + x[17] == 1)
    m.Equation(x[27] + x[28] + x[29] == 1)
    m.Equation(x[39] + x[40] + x[41] == 1)
    m.Equation(x[18] + x[19] + x[20] == 1)
    m.Equation(x[30] + x[31] + x[32] == 1)
    m.Equation(x[42] + x[43] + x[44] == 1)
    m.Equation(x[21] + x[22] + x[23] == 1)
    m.Equation(x[33] + x[34] + x[35] == 1)
    m.Equation(x[45] + x[46] + x[47] == 1)
    m.Minimize(8.901777*x[0] + 31.500244*x[1] + 8.830443*x[2] + 44.463284*x[3] + 7.67896*x[4] + 18.481247*x[5]
        + 8.59441*x[6] + 16.030858*x[7] + 8.457957*x[8] + 42.150945*x[9] + 7.383129*x[10]
        + 18.302417*x[11] + 9.78736*x[12] + 7.150297*x[13] + 762.18757*x[14] + 5.667545*x[15]
        + 6.985505*x[16] + 548.973132*x[17] + 8.086923*x[18] + 7.305482*x[19] + 548.313238*x[20]
        + 8.841205*x[21] + 7.906147*x[22] + 603.217163*x[23] + 9.786044*x[24] + 9.443168*x[25]
        + 557.081304*x[26] + 7.134896*x[27] + 6.142166*x[28] + 546.367328*x[29] + 8.546203*x[30]
        + 8.486733*x[31] + 790.714092*x[32] + 8.776669*x[33] + 8.089341*x[34] + 730.642687*x[35]
        + 9.783984*x[36] + 5.74891*x[37] + 704.946726*x[38] + 7.677559*x[39] + 5.637126*x[40]
        + 529.809494*x[41] + 8.444614*x[42] + 9.701816*x[43] + 976.093632*x[44] + 9.951262*x[45]
        + 6.380789*x[46] + 713.679772*x[47])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
