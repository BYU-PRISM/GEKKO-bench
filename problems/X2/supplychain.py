"""supplychain

Set:          X2, MINLPLib
Application:  Supply Chain Design with Stochastic Inventory Management
Type:         MINLP, minimize
Solver size:  51 variables (3 integer), 30 equations, 24 slacks
Model:        27 variables, 30 constraints (6 equalities), 117 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    2260.256563, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       supplychain.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=28.2665880502051) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=349.499642346026) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=1) for _ in range(18)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    m.Equation(95*x[6] + 157*x[9] + 46*x[12] + 234*x[15] + 75*x[18] + 192*x[21] - x[0]**2 <= 0)
    m.Equation(95*x[7] + 157*x[10] + 46*x[13] + 234*x[16] + 75*x[19] + 192*x[22] - x[1]**2 <= 0)
    m.Equation(95*x[8] + 157*x[11] + 46*x[14] + 234*x[17] + 75*x[20] + 192*x[23] - x[2]**2 <= 0)
    m.Equation(6300*x[6] + 17500*x[9] + 4375*x[12] + 44800*x[15] + 4375*x[18] + 44800*x[21] - x[3]**2 <= 0)
    m.Equation(6300*x[7] + 17500*x[10] + 4375*x[13] + 44800*x[16] + 4375*x[19] + 44800*x[22] - x[4]**2 <= 0)
    m.Equation(6300*x[8] + 17500*x[11] + 4375*x[14] + 44800*x[17] + 4375*x[20] + 44800*x[23] - x[5]**2 <= 0)
    m.Equation(x[6] + x[7] + x[8] == 1)
    m.Equation(x[9] + x[10] + x[11] == 1)
    m.Equation(x[12] + x[13] + x[14] == 1)
    m.Equation(x[15] + x[16] + x[17] == 1)
    m.Equation(x[18] + x[19] + x[20] == 1)
    m.Equation(x[21] + x[22] + x[23] == 1)
    m.Equation(x[6] - x[24] <= 0)
    m.Equation(x[7] - x[25] <= 0)
    m.Equation(x[8] - x[26] <= 0)
    m.Equation(x[9] - x[24] <= 0)
    m.Equation(x[10] - x[25] <= 0)
    m.Equation(x[11] - x[26] <= 0)
    m.Equation(x[12] - x[24] <= 0)
    m.Equation(x[13] - x[25] <= 0)
    m.Equation(x[14] - x[26] <= 0)
    m.Equation(x[15] - x[24] <= 0)
    m.Equation(x[16] - x[25] <= 0)
    m.Equation(x[17] - x[26] <= 0)
    m.Equation(x[18] - x[24] <= 0)
    m.Equation(x[19] - x[25] <= 0)
    m.Equation(x[20] - x[26] <= 0)
    m.Equation(x[21] - x[24] <= 0)
    m.Equation(x[22] - x[25] <= 0)
    m.Equation(x[23] - x[26] <= 0)
    m.Minimize(24.5108139399735*x[0] + 24.5071418162135*x[1] + 24.5120378589786*x[2] + 0.2352*x[3] + 0.2352*x[4]
        + 0.2352*x[5] + 66.5*x[6] + 522.5*x[7] + 750.5*x[8] + 125.6*x[9] + 612.3*x[10] + 628*x[11]
        + 69*x[12] + 32.2*x[13] + 151.8*x[14] + 655.2*x[15] + 175.5*x[16] + 468*x[17] + 330*x[18]
        + 375*x[19] + 75*x[20] + 1728*x[21] + 1190.4*x[22] + 172.8*x[23] + 100*x[24] + 100*x[25]
        + 100*x[26])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
