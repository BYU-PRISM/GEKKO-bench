"""misc-problem

Set:          L5, Meszaros LP collection
Application:  application not documented by the source
Type:         LP, minimize
Solver size:  46 variables (0 integer), 12 equations, 0 slacks
Model:        46 variables, 12 constraints (12 equalities), 120 linear or quadratic nonzeros
Features:     equality constraints only
Reference:    0.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       meszaros-misc__problem.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=12000))
    x.append(m.Var(0, lb=0, ub=7980))
    x += [m.Var(0, lb=0) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=12000))
    x.append(m.Var(0, lb=0, ub=7980))
    x.append(m.Var(0, lb=0))
    x += [m.Var(0, lb=0, ub=1080) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=12000))
    x.append(m.Var(0, lb=0, ub=7980))
    x.append(m.Var(0, lb=0))
    x += [m.Var(0, lb=0, ub=1080) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=12000))
    x.append(m.Var(0, lb=0, ub=7980))
    x.append(m.Var(0, lb=0))
    x += [m.Var(0, lb=0, ub=1080) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=12000))
    x.append(m.Var(0, lb=0, ub=7980))
    x.append(m.Var(0, lb=0))
    x += [m.Var(0, lb=0, ub=1080) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=12000))
    x.append(m.Var(0, lb=0, ub=7980))
    x.append(m.Var(0, lb=0))
    x += [m.Var(0, lb=0, ub=1080) for _ in range(2)]
    m.Equation(x[1] - x[0] == 1000100)
    m.Equation(x[4] - x[2] - x[3] + x[5] == 200)
    m.Equation(x[0] - x[1] - x[6] + x[7] - x[12] + x[13] == 200)
    m.Equation(x[2] + x[3] - x[4] - x[5] - x[8] - x[9] + x[10] + x[11] + x[12] - x[13] == 400)
    m.Equation(x[6] - x[7] - x[14] + x[15] - x[20] + x[21] == 300)
    m.Equation(x[8] + x[9] - x[10] - x[11] - x[16] - x[17] + x[18] + x[19] + x[20] - x[21] == 600)
    m.Equation(x[14] - x[15] - x[22] + x[23] - x[28] + x[29] == 400)
    m.Equation(x[16] + x[17] - x[18] - x[19] - x[24] - x[25] + x[26] + x[27] + x[28] - x[29] == 800)
    m.Equation(x[22] - x[23] - x[30] + x[31] - x[36] + x[37] == 500)
    m.Equation(x[24] + x[25] - x[26] - x[27] - x[32] - x[33] + x[34] + x[35] + x[36] - x[37] == 1000)
    m.Equation(x[30] - x[31] - x[38] + x[39] - x[44] + x[45] == 600)
    m.Equation(x[32] + x[33] - x[34] - x[35] - x[40] - x[41] + x[42] + x[43] + x[44] - x[45] == 1200)
    m.Minimize(10000000*x[0] + 10000000*x[2] + 0.00416667*x[3] + 0.0024975*x[5] + 10000000*x[6] + 10000000*x[8]
        + 0.00416667*x[9] + 0.0024975*x[11] + 0.00124863*x[12] + 0.00124863*x[13] + 10000000*x[14]
        + 10000000*x[16] + 0.00416667*x[17] + 0.0024975*x[19] + 0.00124863*x[20] + 0.00124863*x[21]
        + 10000000*x[22] + 10000000*x[24] + 0.00416667*x[25] + 0.0024975*x[27] + 0.00124863*x[28]
        + 0.00124863*x[29] + 10000000*x[30] + 10000000*x[32] + 0.00416667*x[33] + 0.0024975*x[35]
        + 10000000*x[36] + 10000000*x[37] + 10000000*x[38] + 10000000*x[40] + 0.00416667*x[41]
        + 0.0024975*x[43] + 10000000*x[44] + 10000000*x[45])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
