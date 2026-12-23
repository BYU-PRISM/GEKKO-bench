"""issue-2388

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         LP, minimize
Solver size:  61 variables (0 integer), 34 equations, 21 slacks
Model:        40 variables, 34 constraints (13 equalities), 87 linear or quadratic nonzeros
Features:     fixed variables
Reference:    0.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       issue-2388.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=1) for _ in range(2)]
    x.append(m.Var(0))
    x.append(m.Var(0, lb=0))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, ub=0))
    x.append(m.Var(0))
    x.append(m.Var(0, lb=0, ub=1.20493541546173))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=1.20493541546173))
    x.append(m.Var(0))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0))
    x.append(m.Var(0.18074031231926, lb=0.18074031231926, ub=0.301233853865433))
    x.append(m.Var(0, lb=0, ub=1.20493541546173))
    x.append(m.Var(0, lb=0, ub=0.481974166184692))
    x.append(m.Var(0))
    x.append(m.Var(0, ub=0))
    x.append(m.Var(0))
    x.append(m.Var(0, lb=0, ub=1.20493541546173))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=1.20493541546173))
    x += [m.Var(0) for _ in range(4)]
    x.append(m.Var(0, lb=0))
    x.append(m.Param(1))
    x.append(m.Var(0, lb=0))
    x.append(m.Param(1))
    x += [m.Var(0) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=2) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=0.481974166184692))
    m.Equation(x[6] + x[7] - x[8] == 0)
    m.Equation(x[9] + x[10] - x[11] == 0)
    m.Equation(x[13] - x[12] + x[14] == 0)
    m.Equation(x[15] + x[16] - x[17] == 0)
    m.Equation(x[20] - x[18] - x[19] == 0)
    m.Equation(x[21] + x[22] - x[23] == 0)
    m.Equation(x[25] - x[24] + x[26] == 0)
    m.Equation(-(0.01449347091216*x[27]) - 0.256120772302458*x[28] >= 0)
    m.Equation(-(0.01449347091216*x[29]) - 0.256120772302458*x[30] >= 0)
    m.Equation(-(0.01449347091216*x[27]) - 0.256120772302458*x[28] <= 0)
    m.Equation(-(0.01449347091216*x[29]) - 0.256120772302458*x[30] <= 0)
    m.Equation(-(0.1*x[28]) - 0.1*x[31] - x[32] >= -1)
    m.Equation(-(0.1*x[30]) - 0.1*x[33] - x[34] >= -1)
    m.Equation(0.1*x[28] - 0.1*x[31] + x[32] >= 0)
    m.Equation(0.1*x[30] - 0.1*x[33] + x[34] >= 0)
    m.Equation(x[32] - 0.1*x[28] - 0.1*x[31] <= 1)
    m.Equation(x[34] - 0.1*x[30] - 0.1*x[33] <= 1)
    m.Equation(0.1*x[28] - 0.1*x[31] - x[32] <= 0)
    m.Equation(0.1*x[30] - 0.1*x[33] - x[34] <= 0)
    m.Equation(-(0.014446498627253*x[27]) - 0.255290703510786*x[35] >= 0)
    m.Equation(-(0.014446498627253*x[29]) - 0.255290703510786*x[36] >= 0)
    m.Equation(-(0.014446498627253*x[27]) - 0.255290703510786*x[35] <= 0)
    m.Equation(-(0.014446498627253*x[29]) - 0.255290703510786*x[36] <= 0)
    m.Equation(0.1*x[35] - x[32] - 0.1*x[37] <= 0)
    m.Equation(0.1*x[36] - x[34] - 0.1*x[38] <= 0)
    m.Equation(x[39] == 1)
    m.Equation(x[40] == 1)
    m.Equation(0.234227413705435*x[11] - 0.234227413705435*x[6] + 4.26935508606863*x[28] == 0)
    m.Equation(0.234988995947158*x[8] - 0.234988995947158*x[9] + 4.2555184168065*x[35] == 0)
    m.Equation(x[9] - x[11] >= 10.2)
    m.Equation(x[14] - 0.45*x[27] == 0)
    m.Equation(x[41] - 0.75*x[27] == 0)
    m.Equation(1.5*x[5] + 4.1496*x[25] >= 1.5)
    m.Equation(4.1496*x[25] - 0.5*x[5] <= 1.5)
    m.Minimize(x[4] + x[5])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
