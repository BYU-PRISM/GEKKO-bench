"""trimlon2

Set:          X5, MacMINLP
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  20 variables (8 integer), 12 equations, 12 slacks
Model:        8 variables, 12 constraints (0 equalities), 24 linear or quadratic nonzeros
Features:     nonconvex; pure binary and integer; inequality constraints only; quadratic constraints
Reference:    5.3, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       trimlon2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=0, ub=15, integer=integer) for _ in range(2)]
    x += [m.Var(1, lb=0, ub=5, integer=integer) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    m.Equation(-(x[1]*x[3]) - x[0]*x[2] <= -8)
    m.Equation(-(x[1]*x[5]) - x[0]*x[4] <= -7)
    m.Equation(460*x[2] + 570*x[4] <= 1900)
    m.Equation(460*x[3] + 570*x[5] <= 1900)
    m.Equation(-(460*x[2]) - 570*x[4] <= -1700)
    m.Equation(-(460*x[3]) - 570*x[5] <= -1700)
    m.Equation(x[2] + x[4] <= 5)
    m.Equation(x[3] + x[5] <= 5)
    m.Equation(x[6] - x[0] <= 0)
    m.Equation(x[7] - x[1] <= 0)
    m.Equation(x[0] - 15*x[6] <= 0)
    m.Equation(x[1] - 15*x[7] <= 0)
    m.Minimize(x[0] + x[1] + 0.1*x[6] + 0.2*x[7])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
