"""issue-2300

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         LP, maximize
Solver size:  71 variables (0 integer), 50 equations, 36 slacks
Model:        35 variables, 50 constraints (14 equalities), 146 linear or quadratic nonzeros
Reference:    0.000407354759892, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       issue-2300.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0))
    x += [m.Var(0, lb=0) for _ in range(2)]
    x += [m.Var(0) for _ in range(3)]
    x.append(m.Var(0, lb=0))
    x += [m.Var(0) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(5)]
    x += [m.Var(0) for _ in range(4)]
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0))
    x.append(m.Var(0, lb=0))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0))
    x += [m.Var(0) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(2)]
    m.Equation(-x[11] - x[30] <= 0)
    m.Equation(-x[7] - x[18] <= 0)
    m.Equation(x[23] - x[27] <= 0)
    m.Equation(x[0] + x[2] + x[4] + x[6] + x[8] + x[9] + x[13] + x[16] + x[17] + x[18] + x[19] + x[20] + x[25] + x[27]
        + x[30] + x[33] + x[34] <= 17)
    m.Equation(x[22] - x[5] - x[28] == 0)
    m.Equation(x[10] - x[7] - x[15] + x[22] == 0)
    m.Equation(x[10] - x[25] <= 0)
    m.Equation(x[31] - x[9] <= 0)
    m.Equation(-x[3] - x[13] <= 0)
    m.Equation(x[14] + x[22] + x[31] == 0)
    m.Equation(x[1] - x[0] <= 0)
    m.Equation(x[1] + x[22] == 0)
    m.Equation(x[22] - x[3] - x[21] == 0)
    m.Equation(-x[6] - x[22] <= 0)
    m.Equation(x[26] - x[2] <= 0)
    m.Equation(x[28] - x[4] <= 0)
    m.Equation(x[7] - x[18] <= 0)
    m.Equation(-x[14] - x[33] <= 0)
    m.Equation(x[15] - x[8] <= 0)
    m.Equation(x[22] - x[3] - x[31] == 0)
    m.Equation(-x[4] - x[28] <= 0)
    m.Equation(x[21] - x[34] <= 0)
    m.Equation(-x[0] - x[1] <= 0)
    m.Equation(x[22] - x[7] - x[12] == 0)
    m.Equation(-x[8] - x[15] <= 0)
    m.Equation(x[3] - x[13] <= 0)
    m.Equation(x[22] - x[5] - x[15] - 2.928694748e-05*x[23] == 0)
    m.Equation(-x[21] - x[34] <= 0)
    m.Equation(-x[19] - x[24] <= 0)
    m.Equation(-x[5] - x[16] <= 0)
    m.Equation(-x[9] - x[31] <= 0)
    m.Equation(x[32] - x[20] <= 0)
    m.Equation(x[12] - x[17] <= 0)
    m.Equation(2*x[3] - x[1] + x[7] - x[10] + x[11] - 2*x[12] + 2*x[14] - 2*x[15] + 3*x[21] - 2*x[22]
        - 1.999853566*x[23] - x[24] + x[26] + 5*x[28] + x[29] + 2*x[31] <= 0)
    m.Equation(x[5] - x[16] <= 0)
    m.Equation(x[22] - x[3] - x[7] == 0)
    m.Equation(-x[10] - x[25] <= 0)
    m.Equation(x[21] + x[22] - x[23] == 0)
    m.Equation(x[22] == 0)
    m.Equation(x[22] - x[12] - x[24] == 0)
    m.Equation(x[11] - x[30] <= 0)
    m.Equation(x[14] - x[33] <= 0)
    m.Equation(-x[20] - x[32] <= 0)
    m.Equation(-x[23] - x[27] <= 0)
    m.Equation(x[22] - x[3] - x[7] - x[11] - x[12] == 0)
    m.Equation(-x[12] - x[17] <= 0)
    m.Equation(x[24] - x[19] <= 0)
    m.Equation(x[22] - x[6] <= 0)
    m.Equation(-x[2] - x[26] <= 0)
    m.Equation(x[10] + x[22] + x[26] + x[28] == 0)
    m.Maximize(x[29])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
