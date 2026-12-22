"""sc50b

Set:          L1, Netlib LP
Application:  staircase multistage planning
Type:         LP, minimize
Solver size:  76 variables (0 integer), 48 equations, 28 slacks
Model:        48 variables, 48 constraints (20 equalities), 119 linear or quadratic nonzeros
Reference:    -70.0, optimal (Netlib readme)
Checked:      model equals the source; same answer
Source:       sc50b.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(48)]
    m.Equation(3*x[0] + 3*x[1] + 3*x[2] <= 300)
    m.Equation(x[3] - x[4] == 0)
    m.Equation(x[5] - x[0] == 0)
    m.Equation(x[6] - x[1] == 0)
    m.Equation(x[7] - x[2] == 0)
    m.Equation(x[8] - x[5] <= 0)
    m.Equation(x[9] - x[6] <= 0)
    m.Equation(x[10] - x[7] <= 0)
    m.Equation(3*x[11] - x[8] + 3*x[12] + 3*x[13] <= 300)
    m.Equation(0.4*x[4] - x[9] <= 0)
    m.Equation(0.6*x[4] - x[10] <= 0)
    m.Equation(1.1*x[3] - x[14] == 0)
    m.Equation(x[4] + x[14] - x[15] == 0)
    m.Equation(x[16] - x[5] - x[11] == 0)
    m.Equation(x[17] - x[6] - x[12] == 0)
    m.Equation(x[18] - x[7] - x[13] == 0)
    m.Equation(x[19] - x[16] <= 0)
    m.Equation(x[20] - x[17] <= 0)
    m.Equation(x[21] - x[18] <= 0)
    m.Equation(3*x[22] - x[19] + 3*x[23] + 3*x[24] <= 300)
    m.Equation(0.4*x[15] - x[20] <= 0)
    m.Equation(0.6*x[15] - x[21] <= 0)
    m.Equation(1.1*x[14] - x[25] == 0)
    m.Equation(x[15] + x[25] - x[26] == 0)
    m.Equation(x[27] - x[16] - x[22] == 0)
    m.Equation(x[28] - x[17] - x[23] == 0)
    m.Equation(x[29] - x[18] - x[24] == 0)
    m.Equation(x[30] - x[27] <= 0)
    m.Equation(x[31] - x[28] <= 0)
    m.Equation(x[32] - x[29] <= 0)
    m.Equation(3*x[33] - x[30] + 3*x[34] + 3*x[35] <= 300)
    m.Equation(0.4*x[26] - x[31] <= 0)
    m.Equation(0.6*x[26] - x[32] <= 0)
    m.Equation(1.1*x[25] - x[36] == 0)
    m.Equation(x[26] + x[36] - x[37] == 0)
    m.Equation(x[38] - x[27] - x[33] == 0)
    m.Equation(x[39] - x[28] - x[34] == 0)
    m.Equation(x[40] - x[29] - x[35] == 0)
    m.Equation(x[41] - x[38] <= 0)
    m.Equation(x[42] - x[39] <= 0)
    m.Equation(x[43] - x[40] <= 0)
    m.Equation(3*x[44] - x[41] + 3*x[45] + 3*x[46] <= 300)
    m.Equation(0.4*x[37] - x[42] <= 0)
    m.Equation(0.6*x[37] - x[43] <= 0)
    m.Equation(1.1*x[36] - x[47] == 0)
    m.Equation(0.3*x[45] - 0.7*x[44] + 0.3*x[46] <= 0)
    m.Equation(0.4*x[47] - x[45] <= 0)
    m.Equation(0.6*x[47] - x[46] <= 0)
    m.Minimize(-x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
