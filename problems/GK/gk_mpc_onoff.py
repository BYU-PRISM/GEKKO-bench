"""gk_mpc_onoff

Set:          GK, Gekko models written for solver development
Application:  Gekko linear MPC with on/off integer decisions
Type:         MILP, minimize
Solver size:  134 variables (10 integer), 82 equations, 62 slacks
Model:        72 variables, 82 constraints (20 equalities), 0 linear or quadratic nonzeros
Features:     mixed binary
Reference:    0.0, optimal (model author (HiGHS or exact value))
Checked:      model equals the source; same answer
Source:       gk_mpc_onoff.apm
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(2, lb=-5, ub=5))
    x.append(m.Var(-1, lb=-5, ub=5))
    x.append(m.Var(0, lb=-1, ub=1))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x += [m.Var(0, lb=0, ub=5) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=1))
    x += [m.Var(0, lb=-5, ub=5) for _ in range(2)]
    x.append(m.Var(0, lb=-1, ub=1))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x += [m.Var(0, lb=0, ub=5) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=1))
    x += [m.Var(0, lb=-5, ub=5) for _ in range(2)]
    x.append(m.Var(0, lb=-1, ub=1))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x += [m.Var(0, lb=0, ub=5) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=1))
    x += [m.Var(0, lb=-5, ub=5) for _ in range(2)]
    x.append(m.Var(0, lb=-1, ub=1))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x += [m.Var(0, lb=0, ub=5) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=1))
    x += [m.Var(0, lb=-5, ub=5) for _ in range(2)]
    x.append(m.Var(0, lb=-1, ub=1))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x += [m.Var(0, lb=0, ub=5) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=1))
    x += [m.Var(0, lb=-5, ub=5) for _ in range(2)]
    x.append(m.Var(0, lb=-1, ub=1))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x += [m.Var(0, lb=0, ub=5) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=1))
    x += [m.Var(0, lb=-5, ub=5) for _ in range(2)]
    x.append(m.Var(0, lb=-1, ub=1))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x += [m.Var(0, lb=0, ub=5) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=1))
    x += [m.Var(0, lb=-5, ub=5) for _ in range(2)]
    x.append(m.Var(0, lb=-1, ub=1))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x += [m.Var(0, lb=0, ub=5) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=1))
    x += [m.Var(0, lb=-5, ub=5) for _ in range(2)]
    x.append(m.Var(0, lb=-1, ub=1))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x += [m.Var(0, lb=0, ub=5) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=1))
    x += [m.Var(0, lb=-5, ub=5) for _ in range(2)]
    x.append(m.Var(0, lb=-1, ub=1))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x += [m.Var(0, lb=0, ub=5) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=1))
    x += [m.Var(0, lb=-5, ub=5) for _ in range(2)]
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
    m.Equation(x[70] + x[71] <= 0.05)
    m.Equation(-x[70] - x[71] <= 0.05)
    m.Minimize(0.5*x[3] + 0.5*x[10] + 0.5*x[17] + 0.5*x[24] + 0.5*x[31] + 0.5*x[38] + 0.5*x[45] + 0.5*x[52]
        + 0.5*x[59] + 0.5*x[66] + 2*x[4] + 2*x[11] + 2*x[18] + 2*x[25] + 2*x[32] + 2*x[39] + 2*x[46]
        + 2*x[53] + 2*x[60] + 2*x[67] + 2*x[5] + 2*x[12] + 2*x[19] + 2*x[26] + 2*x[33] + 2*x[40] + 2*x[47]
        + 2*x[54] + 2*x[61] + 2*x[68] + 0.1*x[6] + 0.1*x[13] + 0.1*x[20] + 0.1*x[27] + 0.1*x[34]
        + 0.1*x[41] + 0.1*x[48] + 0.1*x[55] + 0.1*x[62] + 0.1*x[69])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
