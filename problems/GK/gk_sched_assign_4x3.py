"""gk_sched_assign_4x3

Set:          GK, Gekko models written for solver development
Application:  4x3 assignment makespan MILP
Type:         MILP, minimize
Solver size:  16 variables (12 integer), 7 equations, 3 slacks
Model:        13 variables, 7 constraints (4 equalities), 0 linear or quadratic nonzeros
Features:     mixed binary
Reference:    0.0, optimal (model author (HiGHS or exact value))
Checked:      model equals the source; same answer
Source:       gk_sched_assign_4x3.apm
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    x.append(m.Var(6, lb=0, ub=24))
    m.Equation(x[0] + x[1] + x[2] == 1)
    m.Equation(x[3] + x[4] + x[5] == 1)
    m.Equation(x[6] + x[7] + x[8] == 1)
    m.Equation(x[9] + x[10] + x[11] == 1)
    m.Equation(7*x[0] - x[12] + 3*x[3] + 5*x[6] + 9*x[9] >= 0)
    m.Equation(7*x[1] - x[12] + 3*x[4] + 5*x[7] + 9*x[10] >= 0)
    m.Equation(7*x[2] - x[12] + 3*x[5] + 5*x[8] + 9*x[11] >= 0)
    m.Minimize(x[12])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
