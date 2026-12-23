"""gk_minlp_batch3x2

Set:          GK, Gekko models written for solver development
Application:  batch scheduling with quadratic load penalty
Type:         MIQP, minimize
Solver size:  19 variables (6 integer), 11 equations, 8 slacks
Model:        11 variables, 11 constraints (3 equalities), 0 linear or quadratic nonzeros
Features:     convex; mixed binary
Reference:    23.125, optimal (model author (HiGHS or exact value))
Checked:      model equals the source; same answer
Source:       gk_minlp_batch3x2.apm
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(3, lb=0, ub=10))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(3, lb=0, ub=10))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(3, lb=0, ub=10))
    x += [m.Var(0, lb=0, ub=20) for _ in range(2)]
    m.Equation(x[0] + x[1] == 1)
    m.Equation(x[2] - 3*x[0] >= 0)
    m.Equation(x[2] - 5*x[1] >= 0)
    m.Equation(x[3] + x[4] == 1)
    m.Equation(x[5] - 2*x[3] >= 0)
    m.Equation(x[5] - 4*x[4] >= 0)
    m.Equation(x[6] + x[7] == 1)
    m.Equation(x[8] - 6*x[6] >= 0)
    m.Equation(x[8] - 2.5*x[7] >= 0)
    m.Equation(x[9] - 3*x[0] - 2*x[3] - 6*x[6] >= 0)
    m.Equation(x[10] - 5*x[1] - 4*x[4] - 2.5*x[7] >= 0)
    m.Minimize(x[2] + x[5] + x[8] + 0.5*(x[9]*x[9]) + 0.5*(x[10]*x[10]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
