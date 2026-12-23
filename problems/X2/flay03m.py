"""flay03m

Set:          X2, MINLPLib
Application:  Layout
Type:         MINLP, minimize
Solver size:  47 variables (12 integer), 24 equations, 21 slacks
Model:        26 variables, 24 constraints (3 equalities), 83 linear or quadratic nonzeros
Features:     convex; mixed binary; nonlinear constraints; functions: division
Reference:    48.98979486, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       flay03m.nl
Also in:      X3/flay03m
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(1, lb=1, ub=40))
    x.append(m.Var(1, lb=1, ub=50))
    x.append(m.Var(1, lb=1, ub=60))
    x += [m.Var(0, lb=0, ub=29) for _ in range(6)]
    x.append(m.Var(1, lb=1, ub=40))
    x.append(m.Var(1, lb=1, ub=50))
    x.append(m.Var(1, lb=1, ub=60))
    x += [m.Var(0, lb=0, ub=30) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    m.Equation(40/x[0] - x[9] <= 0)
    m.Equation(50/x[1] - x[10] <= 0)
    m.Equation(60/x[2] - x[11] <= 0)
    m.Equation(x[12] - x[3] - x[9] >= 0)
    m.Equation(x[12] - x[4] - x[10] >= 0)
    m.Equation(x[12] - x[5] - x[11] >= 0)
    m.Equation(x[13] - x[0] - x[6] >= 0)
    m.Equation(x[13] - x[1] - x[7] >= 0)
    m.Equation(x[13] - x[2] - x[8] >= 0)
    m.Equation(x[3] - x[4] + x[9] + 69*x[14] <= 69)
    m.Equation(x[3] - x[5] + x[9] + 69*x[15] <= 69)
    m.Equation(x[4] - x[5] + x[10] + 79*x[16] <= 79)
    m.Equation(x[4] - x[3] + x[10] + 79*x[17] <= 79)
    m.Equation(x[5] - x[3] + x[11] + 89*x[18] <= 89)
    m.Equation(x[5] - x[4] + x[11] + 89*x[19] <= 89)
    m.Equation(x[0] + x[6] - x[7] + 69*x[20] <= 69)
    m.Equation(x[0] + x[6] - x[8] + 69*x[21] <= 69)
    m.Equation(x[1] + x[7] - x[8] + 79*x[22] <= 79)
    m.Equation(x[1] - x[6] + x[7] + 79*x[23] <= 79)
    m.Equation(x[2] - x[6] + x[8] + 89*x[24] <= 89)
    m.Equation(x[2] - x[7] + x[8] + 89*x[25] <= 89)
    m.Equation(x[14] + x[17] + x[20] + x[23] == 1)
    m.Equation(x[15] + x[18] + x[21] + x[24] == 1)
    m.Equation(x[16] + x[19] + x[22] + x[25] == 1)
    m.Minimize(2*x[12] + 2*x[13])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
