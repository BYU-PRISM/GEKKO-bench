"""forest6

Set:          L2, Netlib infeasible LP
Application:  infeasible LP collected by J. Chinneck
Type:         LP, minimize
Solver size:  131 variables (0 integer), 66 equations, 36 slacks
Model:        95 variables, 66 constraints (30 equalities), 270 linear or quadratic nonzeros
Features:     infeasible
Reference:    infeasible (Netlib infeasible LP collection)
Checked:      model equals the source; infeasible, as the source
Source:       forest6.mps
Also in:      L5/infeas-forest6, M5/forest6
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=20000))
    x.append(m.Var(0, lb=0, ub=30000))
    x.append(m.Var(0, lb=0, ub=10000))
    x.append(m.Var(0, lb=0, ub=25000))
    x.append(m.Var(0, lb=0, ub=50000))
    x += [m.Var(0, lb=0) for _ in range(90)]
    m.Equation(0.4*x[6] + 0.2*x[9] + 0.3*x[12] + 0.4*x[15] + 0.3*x[18] >= 1050)
    m.Equation(x[0] - x[5] - x[6] - x[7] == 0)
    m.Equation(x[7] - 0.75*x[0] >= 0)
    m.Equation(x[1] - x[8] - x[9] - x[10] == 0)
    m.Equation(x[10] - 0.5*x[1] >= 0)
    m.Equation(x[2] - x[11] - x[12] - x[13] == 0)
    m.Equation(x[13] - 0.25*x[2] >= 0)
    m.Equation(x[3] - x[14] - x[15] - x[16] == 0)
    m.Equation(x[16] - 0.3*x[3] >= 0)
    m.Equation(x[4] - x[17] - x[18] - x[19] == 0)
    m.Equation(x[19] - 0.5*x[4] >= 0)
    m.Equation(0.4*x[21] + 0.2*x[24] + 0.3*x[27] + 0.4*x[30] + 0.3*x[33] >= 1100)
    m.Equation(x[5] - x[20] - x[21] - x[22] == 0)
    m.Equation(x[22] - 0.75*x[5] >= 0)
    m.Equation(x[8] - x[23] - x[24] - x[25] == 0)
    m.Equation(x[25] - 0.5*x[8] >= 0)
    m.Equation(x[11] - x[26] - x[27] - x[28] == 0)
    m.Equation(x[28] - 0.25*x[11] >= 0)
    m.Equation(x[14] - x[29] - x[30] - x[31] == 0)
    m.Equation(x[31] - 0.3*x[14] >= 0)
    m.Equation(x[17] - x[32] - x[33] - x[34] == 0)
    m.Equation(x[34] - 0.5*x[17] >= 0)
    m.Equation(0.4*x[36] + 0.2*x[39] + 0.3*x[42] + 0.4*x[45] + 0.3*x[48] >= 1150)
    m.Equation(x[20] - x[35] - x[36] - x[37] == 0)
    m.Equation(x[37] - 0.75*x[20] >= 0)
    m.Equation(x[23] - x[38] - x[39] - x[40] == 0)
    m.Equation(x[40] - 0.5*x[23] >= 0)
    m.Equation(x[26] - x[41] - x[42] - x[43] == 0)
    m.Equation(x[43] - 0.25*x[26] >= 0)
    m.Equation(x[29] - x[44] - x[45] - x[46] == 0)
    m.Equation(x[46] - 0.3*x[29] >= 0)
    m.Equation(x[32] - x[47] - x[48] - x[49] == 0)
    m.Equation(x[49] - 0.5*x[32] >= 0)
    m.Equation(0.4*x[51] + 0.2*x[54] + 0.3*x[57] + 0.4*x[60] + 0.3*x[63] >= 1200)
    m.Equation(x[35] - x[50] - x[51] - x[52] == 0)
    m.Equation(x[52] - 0.75*x[35] >= 0)
    m.Equation(x[38] - x[53] - x[54] - x[55] == 0)
    m.Equation(x[55] - 0.5*x[38] >= 0)
    m.Equation(x[41] - x[56] - x[57] - x[58] == 0)
    m.Equation(x[58] - 0.25*x[41] >= 0)
    m.Equation(x[44] - x[59] - x[60] - x[61] == 0)
    m.Equation(x[61] - 0.3*x[44] >= 0)
    m.Equation(x[47] - x[62] - x[63] - x[64] == 0)
    m.Equation(x[64] - 0.5*x[47] >= 0)
    m.Equation(0.4*x[66] + 0.2*x[69] + 0.3*x[72] + 0.4*x[75] + 0.3*x[78] >= 1250)
    m.Equation(x[50] - x[65] - x[66] - x[67] == 0)
    m.Equation(x[67] - 0.75*x[50] >= 0)
    m.Equation(x[53] - x[68] - x[69] - x[70] == 0)
    m.Equation(x[70] - 0.5*x[53] >= 0)
    m.Equation(x[56] - x[71] - x[72] - x[73] == 0)
    m.Equation(x[73] - 0.25*x[56] >= 0)
    m.Equation(x[59] - x[74] - x[75] - x[76] == 0)
    m.Equation(x[76] - 0.3*x[59] >= 0)
    m.Equation(x[62] - x[77] - x[78] - x[79] == 0)
    m.Equation(x[79] - 0.5*x[62] >= 0)
    m.Equation(0.4*x[81] + 0.2*x[84] + 0.3*x[87] + 0.4*x[90] + 0.3*x[93] >= 1300)
    m.Equation(x[65] - x[80] - x[81] - x[82] == 0)
    m.Equation(x[82] - 0.75*x[65] >= 0)
    m.Equation(x[68] - x[83] - x[84] - x[85] == 0)
    m.Equation(x[85] - 0.5*x[68] >= 0)
    m.Equation(x[71] - x[86] - x[87] - x[88] == 0)
    m.Equation(x[88] - 0.25*x[71] >= 0)
    m.Equation(x[74] - x[89] - x[90] - x[91] == 0)
    m.Equation(x[91] - 0.3*x[74] >= 0)
    m.Equation(x[77] - x[92] - x[93] - x[94] == 0)
    m.Equation(x[94] - 0.5*x[77] >= 0)
    m.Minimize(9*x[6] + 4.5*x[7] + 13.5*x[9] + 1.8*x[10] + 9*x[12] + 2.7*x[13] + 9*x[15] + 3.6*x[16] + 13.5*x[18]
        + 1.8*x[19] + 8.1*x[21] + 4.05*x[22] + 12.15*x[24] + 1.62*x[25] + 8.1*x[27] + 2.43*x[28]
        + 8.1*x[30] + 3.24*x[31] + 12.15*x[33] + 1.62*x[34] + 7.289999*x[36] + 3.645*x[37] + 10.935*x[39]
        + 1.458*x[40] + 7.289999*x[42] + 2.187*x[43] + 7.289999*x[45] + 2.916*x[46] + 10.935*x[48]
        + 1.458*x[49] + 6.560999*x[51] + 3.2805*x[52] + 9.841498*x[54] + 1.3122*x[55] + 6.560999*x[57]
        + 1.9683*x[58] + 6.560999*x[60] + 2.6244*x[61] + 9.841498*x[63] + 1.3122*x[64] + 5.904899*x[66]
        + 2.95245*x[67] + 8.857349*x[69] + 1.18098*x[70] + 5.904899*x[72] + 1.77147*x[73] + 5.904899*x[75]
        + 2.36196*x[76] + 8.857349*x[78] + 1.18098*x[79] + 5.31441*x[81] + 2.657205*x[82] + 7.971614*x[84]
        + 1.062882*x[85] + 5.31441*x[87] + 1.594323*x[88] + 5.31441*x[90] + 2.125764*x[91]
        + 7.971614*x[93] + 1.062882*x[94])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
