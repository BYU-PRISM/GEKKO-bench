"""gk_sched_assign_6x4

Set:          GK, Gekko models written for solver development
Application:  6x4 assignment makespan, corrected rows, brute 4^6
Type:         MILP, minimize
Solver size:  29 variables (24 integer), 10 equations, 4 slacks
Model:        25 variables, 10 constraints (6 equalities), 0 linear or quadratic nonzeros
Features:     mixed binary
Reference:    9.0, optimal (model author (HiGHS or exact value))
Checked:      model equals the source; same answer
Source:       gk_sched_assign_6x4.apm
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(24)]
    x.append(m.Var(6, lb=0, ub=60))
    m.Equation(x[0] + x[1] + x[2] + x[3] == 1)
    m.Equation(x[4] + x[5] + x[6] + x[7] == 1)
    m.Equation(x[8] + x[9] + x[10] + x[11] == 1)
    m.Equation(x[12] + x[13] + x[14] + x[15] == 1)
    m.Equation(x[16] + x[17] + x[18] + x[19] == 1)
    m.Equation(x[20] + x[21] + x[22] + x[23] == 1)
    m.Equation(x[24] - 3*x[0] - 2*x[4] - 8*x[8] - 8*x[12] - 7*x[16] - 5*x[20] >= 0)
    m.Equation(x[24] - 3*x[1] - 2*x[5] - 8*x[9] - 8*x[13] - 7*x[17] - 5*x[21] >= 0)
    m.Equation(x[24] - 3*x[2] - 2*x[6] - 8*x[10] - 8*x[14] - 7*x[18] - 5*x[22] >= 0)
    m.Equation(x[24] - 3*x[3] - 2*x[7] - 8*x[11] - 8*x[15] - 7*x[19] - 5*x[23] >= 0)
    m.Minimize(x[24])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
