"""misc-refine

Set:          L5, Meszaros LP collection
Application:  application not documented by the source
Type:         LP, minimize
Solver size:  62 variables (0 integer), 29 equations, 29 slacks
Model:        33 variables, 29 constraints (0 equalities), 155 linear or quadratic nonzeros
Features:     inequality constraints only
Reference:    -392691.8, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       meszaros-misc__refine.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=70000))
    x += [m.Var(0, lb=0) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=50000))
    x.append(m.Var(0, lb=0, ub=20000))
    x += [m.Var(0, lb=0) for _ in range(9)]
    x.append(m.Var(15000, lb=15000))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=50000))
    x.append(m.Var(0, lb=0, ub=75000))
    x.append(m.Var(0, lb=0, ub=3300))
    x += [m.Var(0, lb=0) for _ in range(6)]
    m.Equation(x[0] + x[5] + x[9] + x[14] <= 87500)
    m.Equation(x[10] + x[15] + x[17] + x[20] <= 50000)
    m.Equation(x[1] + x[6] + x[13] + x[32] <= 66000)
    m.Equation(x[2] + x[7] <= 50000)
    m.Equation(x[16] + x[19] + x[21] + x[22] + x[23] <= 82500)
    m.Equation(x[27] + x[29] <= 55000)
    m.Equation(x[28] + x[30] <= 66000)
    m.Equation(x[4] + x[8] <= 6300)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13]
        + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25]
        + x[26] + x[27] + x[28] + x[29] <= 415000)
    m.Equation(3*x[0] - 3*x[1] + 7*x[2] + 9*x[3] + 10*x[4] >= 0)
    m.Equation(11*x[5] + 3*x[6] + 15*x[7] + 20*x[8] >= 0)
    m.Equation(x[0] - x[1] - 1.5*x[2] + 66*x[3] - 2*x[4] >= 0)
    m.Equation(0.5*x[5] - 3.5*x[6] - 2*x[7] + 3.5*x[8] >= 0)
    m.Equation(0.5*x[9] - 2.5*x[10] - 0.5*x[11] - 3.5*x[12] + 3.5*x[13] >= 0)
    m.Equation(3*x[15] + 0.5*x[16] + x[31] >= 0)
    m.Equation(3*x[17] + 1.5*x[18] + 0.5*x[19] >= 0)
    m.Equation(3*x[20] + 0.5*x[21] >= 0)
    m.Equation(x[23] + 8*x[24] + 12*x[25] >= 0)
    m.Equation(12*x[26] + 8*x[27] + 5*x[28] >= 0)
    m.Equation(7*x[29] + 3*x[30] >= 0)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] >= 40000)
    m.Equation(x[5] + x[6] + x[7] + x[8] >= 18500)
    m.Equation(x[9] + x[10] + x[11] + x[12] + x[13] >= 15000)
    m.Equation(x[14] + x[15] + x[16] >= 1200)
    m.Equation(x[17] + x[18] + x[19] >= 1500)
    m.Equation(x[20] + x[21] >= 1000)
    m.Equation(x[23] + x[24] + x[25] >= 80000)
    m.Equation(x[26] + x[27] + x[28] >= 18000)
    m.Equation(x[29] + x[30] >= 60000)
    m.Minimize(0.24*x[0] + 0.27*x[1] + 0.25*x[2] + 0.29*x[3] + 0.23*x[4] + 0.15*x[5] + 0.18*x[6] + 0.16*x[7]
        + 0.14*x[8] - 0.78*x[9] + 0.15*x[10] - 0.25*x[11] + 0.1*x[12] - 0.75*x[13] - 0.18*x[14]
        + 0.75*x[15] + 0.55*x[16] + 1.05*x[17] + 0.15*x[18] - 0.15*x[19] + 0.35*x[20] + 0.15*x[21]
        + 0.11*x[22] - 4.35*x[23] + 0.15*x[24] + 0.1*x[25] + 0.13*x[26] + 0.09*x[27] + 0.05*x[28]
        + 0.24*x[29] + 0.2*x[30])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
