"""ex1263a

Set:          X1, SHOT test sets
Application:  Trim loss minimization problem
Type:         MINLP, minimize
Solver size:  59 variables (24 integer), 35 equations, 35 slacks
Model:        24 variables, 35 constraints (0 equalities), 120 linear or quadratic nonzeros
Features:     nonconvex; pure binary and integer; inequality constraints only; quadratic constraints
Reference:    19.6, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex1263a.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(16)]
    x += [m.Var(0, lb=0, ub=30, integer=integer) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    m.Equation(x[16]*x[0] + x[17]*x[1] + x[18]*x[2] + x[19]*x[3] >= 15)
    m.Equation(x[16]*x[4] + x[17]*x[5] + x[18]*x[6] + x[19]*x[7] >= 28)
    m.Equation(x[16]*x[8] + x[17]*x[9] + x[18]*x[10] + x[19]*x[11] >= 21)
    m.Equation(x[16]*x[12] + x[17]*x[13] + x[18]*x[14] + x[19]*x[15] >= 30)
    m.Equation(1750*x[20] - 290*x[0] - 315*x[4] - 350*x[8] - 455*x[12] <= 0)
    m.Equation(1750*x[21] - 290*x[1] - 315*x[5] - 350*x[9] - 455*x[13] <= 0)
    m.Equation(1750*x[22] - 290*x[2] - 315*x[6] - 350*x[10] - 455*x[14] <= 0)
    m.Equation(1750*x[23] - 290*x[3] - 315*x[7] - 350*x[11] - 455*x[15] <= 0)
    m.Equation(290*x[0] + 315*x[4] + 350*x[8] + 455*x[12] - 1850*x[20] <= 0)
    m.Equation(290*x[1] + 315*x[5] + 350*x[9] + 455*x[13] - 1850*x[21] <= 0)
    m.Equation(290*x[2] + 315*x[6] + 350*x[10] + 455*x[14] - 1850*x[22] <= 0)
    m.Equation(290*x[3] + 315*x[7] + 350*x[11] + 455*x[15] - 1850*x[23] <= 0)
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
    m.Equation(x[16] - 30*x[20] <= 0)
    m.Equation(x[17] - 30*x[21] <= 0)
    m.Equation(x[18] - 30*x[22] <= 0)
    m.Equation(x[19] - 30*x[23] <= 0)
    m.Equation(x[16] + x[17] + x[18] + x[19] >= 19)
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
