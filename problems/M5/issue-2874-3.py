"""issue-2874-3

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  20 variables (3 integer), 16 equations, 16 slacks
Model:        4 variables, 16 constraints (0 equalities), 43 linear or quadratic nonzeros
Features:     infeasible; mixed integer; inequality constraints only
Reference:    infeasible (HiGHS on the source file)
Checked:      model equals the source; infeasible, as the source
Source:       issue-2874-3.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=-100, ub=100))
    x += [m.Var(0, lb=-100, ub=100, integer=integer) for _ in range(3)]
    m.Equation(45.74*x[0] - 11.59*x[3] <= 710.9273)
    m.Equation(54.08*x[0] - 20.37*x[1] <= -435.27)
    m.Equation(-(76.4*x[0]) - 76.64*x[3] <= -622.1636)
    m.Equation(35.72*x[1] - 58.46*x[3] <= 40.6903)
    m.Equation(84.41*x[2] - 78.36*x[1] - 92.55*x[3] <= 1097.7054)
    m.Equation(-(51.14*x[1]) - 72.88*x[3] <= -1448.7703)
    m.Equation(19.96*x[0] + 81.1*x[1] - 81.57*x[2] + 85.1*x[3] >= 1319.156)
    m.Equation(20.97*x[0] + 97.47*x[1] - 42.59*x[3] >= 2.0384)
    m.Equation(27.51*x[0] - 73.23*x[2] - 32.53*x[3] <= -175.4953)
    m.Equation(87.75*x[1] + 72.75*x[2] - 7.64*x[3] >= 550.8521)
    m.Equation(-(31.34*x[3]) <= -525.812)
    m.Equation(12.51*x[2] >= -16.9499)
    m.Equation(-(87.71*x[0]) - 57.19*x[2] - 41.54*x[3] <= -528.82)
    m.Equation(-(29.37*x[2]) - 81.72*x[3] <= 433.1)
    m.Equation(46.82*x[2] + 0.31*x[3] >= 166.686)
    m.Equation(144.39*x[1] - 232.53*x[0] - 262.87*x[2] - 478.29*x[3] <= -69801.97398262)
    m.Minimize(356.42*x[1] - 144.12*x[0] + 286.1*x[2] + 358.67*x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
