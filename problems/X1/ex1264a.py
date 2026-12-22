"""ex1264a

Set:          X1, SHOT test sets
Application:  Trim loss minimization problem
Type:         MINLP, minimize
Solver size:  59 variables (24 integer), 35 equations, 35 slacks
Model:        24 variables, 35 constraints (0 equalities), 120 linear or quadratic nonzeros
Features:     nonconvex; pure binary and integer; inequality constraints only; quadratic constraints
Reference:    8.6, optimal (SCIP on the source file)
Checked:      model equals the source; not solved in the time limit
Source:       ex1264a.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(16)]
    x.append(m.Var(0, lb=0, ub=15, integer=integer))
    x.append(m.Var(0, lb=0, ub=12, integer=integer))
    x.append(m.Var(0, lb=0, ub=9, integer=integer))
    x.append(m.Var(0, lb=0, ub=6, integer=integer))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    m.Equation(x[16]*x[0] + x[17]*x[1] + x[18]*x[2] + x[19]*x[3] >= 9)
    m.Equation(x[16]*x[4] + x[17]*x[5] + x[18]*x[6] + x[19]*x[7] >= 7)
    m.Equation(x[16]*x[8] + x[17]*x[9] + x[18]*x[10] + x[19]*x[11] >= 12)
    m.Equation(x[16]*x[12] + x[17]*x[13] + x[18]*x[14] + x[19]*x[15] >= 11)
    m.Equation(1700*x[20] - 330*x[0] - 360*x[4] - 385*x[8] - 415*x[12] <= 0)
    m.Equation(1700*x[21] - 330*x[1] - 360*x[5] - 385*x[9] - 415*x[13] <= 0)
    m.Equation(1700*x[22] - 330*x[2] - 360*x[6] - 385*x[10] - 415*x[14] <= 0)
    m.Equation(1700*x[23] - 330*x[3] - 360*x[7] - 385*x[11] - 415*x[15] <= 0)
    m.Equation(330*x[0] + 360*x[4] + 385*x[8] + 415*x[12] - 1900*x[20] <= 0)
    m.Equation(330*x[1] + 360*x[5] + 385*x[9] + 415*x[13] - 1900*x[21] <= 0)
    m.Equation(330*x[2] + 360*x[6] + 385*x[10] + 415*x[14] - 1900*x[22] <= 0)
    m.Equation(330*x[3] + 360*x[7] + 385*x[11] + 415*x[15] - 1900*x[23] <= 0)
    m.Equation(x[20] - x[0] - x[4] - x[8] - x[12] <= 0)
    m.Equation(x[21] - x[1] - x[5] - x[9] - x[13] <= 0)
    m.Equation(x[22] - x[2] - x[6] - x[10] - x[14] <= 0)
    m.Equation(x[23] - x[3] - x[7] - x[11] - x[15] <= 0)
    m.Equation(x[0] + x[4] + x[8] + x[12] - 5*x[20] <= 0)
    m.Equation(x[1] + x[5] + x[9] + x[13] - 5*x[21] <= 0)
    m.Equation(x[2] + x[6] + x[10] + x[14] - 5*x[22] <= 0)
    m.Equation(x[3] + x[7] + x[11] + x[15] - 5*x[23] <= 0)
    m.Equation(x[20] - x[16] <= 0)
    m.Equation(x[21] - x[17] <= 0)
    m.Equation(x[22] - x[18] <= 0)
    m.Equation(x[23] - x[19] <= 0)
    m.Equation(x[16] - 15*x[20] <= 0)
    m.Equation(x[17] - 12*x[21] <= 0)
    m.Equation(x[18] - 9*x[22] <= 0)
    m.Equation(x[19] - 6*x[23] <= 0)
    m.Equation(x[16] + x[17] + x[18] + x[19] >= 8)
    m.Equation(x[21] - x[20] <= 0)
    m.Equation(x[22] - x[21] <= 0)
    m.Equation(x[23] - x[22] <= 0)
    m.Equation(x[17] - x[16] <= 0)
    m.Equation(x[18] - x[17] <= 0)
    m.Equation(x[19] - x[18] <= 0)
    m.Minimize(0.1*x[20] + 0.2*x[21] + 0.3*x[22] + 0.4*x[23] + x[16] + x[17] + x[18] + x[19])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
