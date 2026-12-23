"""ex3pb

Set:          X2, MINLPLib
Application:  Process selection
Type:         MINLP, minimize
Solver size:  46 variables (8 integer), 31 equations, 14 slacks
Model:        32 variables, 31 constraints (17 equalities), 94 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; nonlinear constraints; functions: exp
Reference:    68.00974405, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex3pb.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(1.5, lb=0, ub=2))
    x.append(m.Var(0, lb=0, ub=2))
    x.append(m.Var(0.75, lb=0, ub=100))
    x.append(m.Var(1.5, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(2, lb=0))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0.75, lb=0))
    x += [m.Var(0.5, lb=0) for _ in range(2)]
    x.append(m.Var(0.75, lb=0, ub=2))
    x.append(m.Var(0, lb=0, ub=1))
    x.append(m.Var(1.5, lb=0))
    x.append(m.Var(1.34, lb=0))
    x.append(m.Var(2, lb=0))
    x.append(m.Var(0, lb=0, ub=1))
    x += [m.Var(0, lb=0) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=2) for _ in range(3)]
    x.append(m.Var(1.7, lb=0))
    x.append(m.Var(1.5, lb=0))
    x.append(m.Var(0.5, lb=0, ub=3))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    m.Equation(m.exp(x[0]) - x[5] == 1)
    m.Equation(m.exp(0.833333333333333*x[1]) - x[6] == 1)
    m.Equation(m.exp(0.666666666666667*x[3]) - x[19] == 1)
    m.Equation(m.exp(x[4]) - x[20] == 1)
    m.Equation(m.exp(x[2]) - x[11] - x[18] == 1)
    m.Equation(1.5*x[10] - x[9] + x[11] == 0)
    m.Equation(1.25*x[13] - x[14] + 1.25*x[15] == 0)
    m.Equation(x[16] - 2*x[17] == 0)
    m.Equation(x[14] - x[19] - x[20] == 0)
    m.Equation(x[18] - x[10] - x[17] - x[23] == 0)
    m.Equation(x[12] - x[13] - x[16] == 0)
    m.Equation(x[0] + x[1] - x[7] - x[12] == 0)
    m.Equation(x[7] - x[8] - x[9] == 0)
    m.Equation(x[21] - x[3] - x[4] == 0)
    m.Equation(x[21] - x[15] - x[22] == 0)
    m.Equation(x[11] - 0.8*x[18] <= 0)
    m.Equation(x[11] - 0.4*x[18] >= 0)
    m.Equation(x[13] - 5*x[15] <= 0)
    m.Equation(x[13] - 2*x[15] >= 0)
    m.Equation(x[5] - 10*x[31] <= 0)
    m.Equation(x[6] - 10*x[24] <= 0)
    m.Equation(x[10] - 10*x[25] <= 0)
    m.Equation(x[13] + x[15] - 10*x[26] <= 0)
    m.Equation(x[16] - 10*x[27] <= 0)
    m.Equation(x[19] - 10*x[28] <= 0)
    m.Equation(x[20] - 10*x[29] <= 0)
    m.Equation(x[11] + x[18] - 10*x[30] <= 0)
    m.Equation(x[24] + x[31] == 1)
    m.Equation(x[26] + x[27] <= 1)
    m.Equation(x[28] - x[26] + x[29] == 0)
    m.Equation(x[25] - x[30] <= 0)
    m.Minimize(x[5] - 10*x[0] - 15*x[1] - 65*x[2] - 60*x[3] - 80*x[4] + x[6] - 40*x[10] + 15*x[11] + 15*x[15]
        + 80*x[18] + 25*x[19] + 35*x[20] - 35*x[23] + 8*x[24] + 6*x[25] + 10*x[26] + 6*x[27] + 7*x[28]
        + 4*x[29] + 5*x[30] + 5*x[31] + 122)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
