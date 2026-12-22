"""issue-2585

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  10 variables (2 integer), 6 equations, 6 slacks
Model:        4 variables, 6 constraints (0 equalities), 19 linear or quadratic nonzeros
Features:     mixed integer; inequality constraints only
Reference:    -175.91, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       issue-2585.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=-100, ub=100) for _ in range(2)]
    x += [m.Var(0, lb=-100, ub=100, integer=integer) for _ in range(2)]
    m.Equation(96.55*x[0] - 32.45*x[2] + 88.78*x[3] <= 1216.06)
    m.Equation(-(3.14*x[0]) - 78.02*x[1] <= -50.5404)
    m.Equation(11.8*x[1] - 21.94*x[2] <= 3.422)
    m.Equation(91.59*x[2] - 10.58*x[3] <= -35.25)
    m.Equation(79.17*x[0] + 1.73*x[1] - 73.23*x[3] <= 411.403)
    m.Equation(76.88*x[3] - 10.61*x[0] - 94.66*x[1] <= 195.69)
    m.Minimize(5*x[1] - 24*x[0] + 7.4*x[2] + 9*x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
