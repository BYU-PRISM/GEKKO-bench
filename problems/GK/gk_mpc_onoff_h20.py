"""gk_mpc_onoff_h20

Set:          GK, Gekko models written for solver development
Application:  Gekko linear MPC horizon 20, pinned initial condition
Type:         MILP, minimize
Solver size:  264 variables (20 integer), 164 equations, 122 slacks
Model:        142 variables, 164 constraints (42 equalities), 0 linear or quadratic nonzeros
Features:     mixed binary
Reference:    17.926178465, optimal (model author (HiGHS or exact value))
Checked:      model equals the source; same answer
Source:       gk_mpc_onoff_h20.apm
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x0 = [2, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0]
    lb = [-5, -5, -1, 0, 0, 0, 0, -5, -5, -1, 0, 0, 0, 0, -5, -5, -1, 0, 0, 0, 0, -5, -5, -1, 0, 0, 0, 0, -5, -5, 
        -1, 0, 0, 0, 0, -5, -5, -1, 0, 0, 0, 0, -5, -5, -1, 0, 0, 0, 0, -5, -5, -1, 0, 0, 0, 0, -5, -5, -1, 0, 
        0, 0, 0, -5, -5, -1, 0, 0, 0, 0, -5, -5, -1, 0, 0, 0, 0, -5, -5, -1, 0, 0, 0, 0, -5, -5, -1, 0, 0, 0, 
        0, -5, -5, -1, 0, 0, 0, 0, -5, -5, -1, 0, 0, 0, 0, -5, -5, -1, 0, 0, 0, 0, -5, -5, -1, 0, 0, 0, 0, -5, 
        -5, -1, 0, 0, 0, 0, -5, -5, -1, 0, 0, 0, 0, -5, -5, -1, 0, 0, 0, 0, -5, -5]
    ub = [5, 5, 1, 1, 5, 5, 1, 5, 5, 1, 1, 5, 5, 1, 5, 5, 1, 1, 5, 5, 1, 5, 5, 1, 1, 5, 5, 1, 5, 5, 1, 1, 5, 5, 
        1, 5, 5, 1, 1, 5, 5, 1, 5, 5, 1, 1, 5, 5, 1, 5, 5, 1, 1, 5, 5, 1, 5, 5, 1, 1, 5, 5, 1, 5, 5, 1, 1, 5, 
        5, 1, 5, 5, 1, 1, 5, 5, 1, 5, 5, 1, 1, 5, 5, 1, 5, 5, 1, 1, 5, 5, 1, 5, 5, 1, 1, 5, 5, 1, 5, 5, 1, 1, 
        5, 5, 1, 5, 5, 1, 1, 5, 5, 1, 5, 5, 1, 1, 5, 5, 1, 5, 5, 1, 1, 5, 5, 1, 5, 5, 1, 1, 5, 5, 1, 5, 5, 1, 
        1, 5, 5, 1, 5, 5]
    ints = {3, 10, 17, 24, 31, 38, 45, 52, 59, 66, 73, 80, 87, 94, 101, 108, 115, 122, 129, 136}
    x = [m.Var(x0[i], lb=lb[i], ub=ub[i], integer=integer and i in ints) for i in range(142)]
    m.Equation(x[0] == 2)
    m.Equation(x[1] == -1)
    m.Equation(0.1*x[3] - 0.2*x[2] - 0.9*x[0] + x[7] == 0)
    m.Equation(0.05*x[2] - 0.3*x[3] - 0.7*x[1] + x[8] == 0)
    m.Equation(x[4] - x[0] >= 0)
    m.Equation(x[4] + x[0] >= 0)
    m.Equation(x[5] - x[1] >= 0)
    m.Equation(x[5] + x[1] >= 0)
    m.Equation(x[6] - x[2] >= 0)
    m.Equation(x[6] + x[2] >= 0)
    m.Equation(0.1*x[10] - 0.2*x[9] - 0.9*x[7] + x[14] == 0)
    m.Equation(0.05*x[9] - 0.3*x[10] - 0.7*x[8] + x[15] == 0)
    m.Equation(x[11] - x[7] >= 0)
    m.Equation(x[11] + x[7] >= 0)
    m.Equation(x[12] - x[8] >= 0)
    m.Equation(x[12] + x[8] >= 0)
    m.Equation(x[13] - x[9] >= 0)
    m.Equation(x[13] + x[9] >= 0)
    m.Equation(0.1*x[17] - 0.2*x[16] - 0.9*x[14] + x[21] == 0)
    m.Equation(0.05*x[16] - 0.3*x[17] - 0.7*x[15] + x[22] == 0)
    m.Equation(x[18] - x[14] >= 0)
    m.Equation(x[18] + x[14] >= 0)
    m.Equation(x[19] - x[15] >= 0)
    m.Equation(x[19] + x[15] >= 0)
    m.Equation(x[20] - x[16] >= 0)
    m.Equation(x[20] + x[16] >= 0)
    m.Equation(0.1*x[24] - 0.2*x[23] - 0.9*x[21] + x[28] == 0)
    m.Equation(0.05*x[23] - 0.3*x[24] - 0.7*x[22] + x[29] == 0)
    m.Equation(x[25] - x[21] >= 0)
    m.Equation(x[25] + x[21] >= 0)
    m.Equation(x[26] - x[22] >= 0)
    m.Equation(x[26] + x[22] >= 0)
    m.Equation(x[27] - x[23] >= 0)
    m.Equation(x[27] + x[23] >= 0)
    m.Equation(0.1*x[31] - 0.2*x[30] - 0.9*x[28] + x[35] == 0)
    m.Equation(0.05*x[30] - 0.3*x[31] - 0.7*x[29] + x[36] == 0)
    m.Equation(x[32] - x[28] >= 0)
    m.Equation(x[32] + x[28] >= 0)
    m.Equation(x[33] - x[29] >= 0)
    m.Equation(x[33] + x[29] >= 0)
    m.Equation(x[34] - x[30] >= 0)
    m.Equation(x[34] + x[30] >= 0)
    m.Equation(0.1*x[38] - 0.2*x[37] - 0.9*x[35] + x[42] == 0)
    m.Equation(0.05*x[37] - 0.3*x[38] - 0.7*x[36] + x[43] == 0)
    m.Equation(x[39] - x[35] >= 0)
    m.Equation(x[39] + x[35] >= 0)
    m.Equation(x[40] - x[36] >= 0)
    m.Equation(x[40] + x[36] >= 0)
    m.Equation(x[41] - x[37] >= 0)
    m.Equation(x[41] + x[37] >= 0)
    m.Equation(0.1*x[45] - 0.2*x[44] - 0.9*x[42] + x[49] == 0)
    m.Equation(0.05*x[44] - 0.3*x[45] - 0.7*x[43] + x[50] == 0)
    m.Equation(x[46] - x[42] >= 0)
    m.Equation(x[46] + x[42] >= 0)
    m.Equation(x[47] - x[43] >= 0)
    m.Equation(x[47] + x[43] >= 0)
    m.Equation(x[48] - x[44] >= 0)
    m.Equation(x[48] + x[44] >= 0)
    m.Equation(0.1*x[52] - 0.2*x[51] - 0.9*x[49] + x[56] == 0)
    m.Equation(0.05*x[51] - 0.3*x[52] - 0.7*x[50] + x[57] == 0)
    m.Equation(x[53] - x[49] >= 0)
    m.Equation(x[53] + x[49] >= 0)
    m.Equation(x[54] - x[50] >= 0)
    m.Equation(x[54] + x[50] >= 0)
    m.Equation(x[55] - x[51] >= 0)
    m.Equation(x[55] + x[51] >= 0)
    m.Equation(0.1*x[59] - 0.2*x[58] - 0.9*x[56] + x[63] == 0)
    m.Equation(0.05*x[58] - 0.3*x[59] - 0.7*x[57] + x[64] == 0)
    m.Equation(x[60] - x[56] >= 0)
    m.Equation(x[60] + x[56] >= 0)
    m.Equation(x[61] - x[57] >= 0)
    m.Equation(x[61] + x[57] >= 0)
    m.Equation(x[62] - x[58] >= 0)
    m.Equation(x[62] + x[58] >= 0)
    m.Equation(0.1*x[66] - 0.2*x[65] + x[70] - 0.9*x[63] == 0)
    m.Equation(0.05*x[65] - 0.3*x[66] + x[71] - 0.7*x[64] == 0)
    m.Equation(x[67] - x[63] >= 0)
    m.Equation(x[67] + x[63] >= 0)
    m.Equation(x[68] - x[64] >= 0)
    m.Equation(x[68] + x[64] >= 0)
    m.Equation(x[69] - x[65] >= 0)
    m.Equation(x[69] + x[65] >= 0)
    m.Equation(0.1*x[73] - 0.2*x[72] - 0.9*x[70] + x[77] == 0)
    m.Equation(0.05*x[72] - 0.3*x[73] - 0.7*x[71] + x[78] == 0)
    m.Equation(x[74] - x[70] >= 0)
    m.Equation(x[74] + x[70] >= 0)
    m.Equation(x[75] - x[71] >= 0)
    m.Equation(x[75] + x[71] >= 0)
    m.Equation(x[76] - x[72] >= 0)
    m.Equation(x[76] + x[72] >= 0)
    m.Equation(0.1*x[80] - 0.2*x[79] - 0.9*x[77] + x[84] == 0)
    m.Equation(0.05*x[79] - 0.3*x[80] - 0.7*x[78] + x[85] == 0)
    m.Equation(x[81] - x[77] >= 0)
    m.Equation(x[81] + x[77] >= 0)
    m.Equation(x[82] - x[78] >= 0)
    m.Equation(x[82] + x[78] >= 0)
    m.Equation(x[83] - x[79] >= 0)
    m.Equation(x[83] + x[79] >= 0)
    m.Equation(0.1*x[87] - 0.2*x[86] - 0.9*x[84] + x[91] == 0)
    m.Equation(0.05*x[86] - 0.3*x[87] - 0.7*x[85] + x[92] == 0)
    m.Equation(x[88] - x[84] >= 0)
    m.Equation(x[88] + x[84] >= 0)
    m.Equation(x[89] - x[85] >= 0)
    m.Equation(x[89] + x[85] >= 0)
    m.Equation(x[90] - x[86] >= 0)
    m.Equation(x[90] + x[86] >= 0)
    m.Equation(0.1*x[94] - 0.2*x[93] - 0.9*x[91] + x[98] == 0)
    m.Equation(0.05*x[93] - 0.3*x[94] - 0.7*x[92] + x[99] == 0)
    m.Equation(x[95] - x[91] >= 0)
    m.Equation(x[95] + x[91] >= 0)
    m.Equation(x[96] - x[92] >= 0)
    m.Equation(x[96] + x[92] >= 0)
    m.Equation(x[97] - x[93] >= 0)
    m.Equation(x[97] + x[93] >= 0)
    m.Equation(0.1*x[101] - 0.2*x[100] - 0.9*x[98] + x[105] == 0)
    m.Equation(0.05*x[100] - 0.3*x[101] - 0.7*x[99] + x[106] == 0)
    m.Equation(x[102] - x[98] >= 0)
    m.Equation(x[102] + x[98] >= 0)
    m.Equation(x[103] - x[99] >= 0)
    m.Equation(x[103] + x[99] >= 0)
    m.Equation(x[104] - x[100] >= 0)
    m.Equation(x[104] + x[100] >= 0)
    m.Equation(0.1*x[108] - 0.2*x[107] - 0.9*x[105] + x[112] == 0)
    m.Equation(0.05*x[107] - 0.3*x[108] - 0.7*x[106] + x[113] == 0)
    m.Equation(x[109] - x[105] >= 0)
    m.Equation(x[109] + x[105] >= 0)
    m.Equation(x[110] - x[106] >= 0)
    m.Equation(x[110] + x[106] >= 0)
    m.Equation(x[111] - x[107] >= 0)
    m.Equation(x[111] + x[107] >= 0)
    m.Equation(0.1*x[115] - 0.2*x[114] - 0.9*x[112] + x[119] == 0)
    m.Equation(0.05*x[114] - 0.3*x[115] - 0.7*x[113] + x[120] == 0)
    m.Equation(x[116] - x[112] >= 0)
    m.Equation(x[116] + x[112] >= 0)
    m.Equation(x[117] - x[113] >= 0)
    m.Equation(x[117] + x[113] >= 0)
    m.Equation(x[118] - x[114] >= 0)
    m.Equation(x[118] + x[114] >= 0)
    m.Equation(0.1*x[122] - 0.2*x[121] - 0.9*x[119] + x[126] == 0)
    m.Equation(0.05*x[121] - 0.3*x[122] - 0.7*x[120] + x[127] == 0)
    m.Equation(x[123] - x[119] >= 0)
    m.Equation(x[123] + x[119] >= 0)
    m.Equation(x[124] - x[120] >= 0)
    m.Equation(x[124] + x[120] >= 0)
    m.Equation(x[125] - x[121] >= 0)
    m.Equation(x[125] + x[121] >= 0)
    m.Equation(0.1*x[129] - 0.2*x[128] - 0.9*x[126] + x[133] == 0)
    m.Equation(0.05*x[128] - 0.3*x[129] - 0.7*x[127] + x[134] == 0)
    m.Equation(x[130] - x[126] >= 0)
    m.Equation(x[130] + x[126] >= 0)
    m.Equation(x[131] - x[127] >= 0)
    m.Equation(x[131] + x[127] >= 0)
    m.Equation(x[132] - x[128] >= 0)
    m.Equation(x[132] + x[128] >= 0)
    m.Equation(0.1*x[136] - 0.2*x[135] - 0.9*x[133] + x[140] == 0)
    m.Equation(0.05*x[135] - 0.3*x[136] - 0.7*x[134] + x[141] == 0)
    m.Equation(x[137] - x[133] >= 0)
    m.Equation(x[137] + x[133] >= 0)
    m.Equation(x[138] - x[134] >= 0)
    m.Equation(x[138] + x[134] >= 0)
    m.Equation(x[139] - x[135] >= 0)
    m.Equation(x[139] + x[135] >= 0)
    m.Equation(x[140] + x[141] <= 0.05)
    m.Equation(-x[140] - x[141] <= 0.05)
    m.Minimize(0.5*x[3] + 0.5*x[73] + 0.5*x[80] + 0.5*x[87] + 0.5*x[94] + 0.5*x[101] + 0.5*x[108] + 0.5*x[115]
        + 0.5*x[122] + 0.5*x[129] + 0.5*x[136] + 0.5*x[10] + 0.5*x[17] + 0.5*x[24] + 0.5*x[31] + 0.5*x[38]
        + 0.5*x[45] + 0.5*x[52] + 0.5*x[59] + 0.5*x[66] + 2*x[4] + 2*x[74] + 2*x[81] + 2*x[88] + 2*x[95]
        + 2*x[102] + 2*x[109] + 2*x[116] + 2*x[123] + 2*x[130] + 2*x[137] + 2*x[11] + 2*x[18] + 2*x[25]
        + 2*x[32] + 2*x[39] + 2*x[46] + 2*x[53] + 2*x[60] + 2*x[67] + 2*x[5] + 2*x[75] + 2*x[82] + 2*x[89]
        + 2*x[96] + 2*x[103] + 2*x[110] + 2*x[117] + 2*x[124] + 2*x[131] + 2*x[138] + 2*x[12] + 2*x[19]
        + 2*x[26] + 2*x[33] + 2*x[40] + 2*x[47] + 2*x[54] + 2*x[61] + 2*x[68] + 0.1*x[6] + 0.1*x[76]
        + 0.1*x[83] + 0.1*x[90] + 0.1*x[97] + 0.1*x[104] + 0.1*x[111] + 0.1*x[118] + 0.1*x[125]
        + 0.1*x[132] + 0.1*x[139] + 0.1*x[13] + 0.1*x[20] + 0.1*x[27] + 0.1*x[34] + 0.1*x[41] + 0.1*x[48]
        + 0.1*x[55] + 0.1*x[62] + 0.1*x[69])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
