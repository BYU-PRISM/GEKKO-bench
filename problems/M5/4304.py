"""4304

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MINLP, minimize
Solver size:  15 variables (5 integer), 4 equations, 4 slacks
Model:        11 variables, 4 constraints (0 equalities), 15 linear or quadratic nonzeros
Features:     convexity not established; mixed integer; inequality constraints only; nonlinear constraints;
              functions: exp
Reference:    -42.0, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       4304.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=-3, ub=3) for _ in range(4)]
    x += [m.Var(0, lb=-3, ub=3, integer=integer) for _ in range(5)]
    x += [m.Var(0, lb=-3, ub=3) for _ in range(2)]
    m.Equation(3*(x[1]*x[5]*x[2]) + 2*x[7]**3 + 3*(x[6]*x[4]) - 3*x[2]**3 - 4*x[0]**2 + x[4]**3 + 2*m.exp(x[3])
        - 6*(x[3]*x[2]) + 7*m.exp(x[8]) <= -111)
    m.Equation(4*x[4] + 3*x[2] + 6*x[6] + 5*x[1] + 6*x[9] >= -31)
    m.Equation(-(3*x[0]) <= 0)
    m.Equation(3*x[2] - x[6] - 4*x[8] <= 0)
    m.Minimize(7*x[0] + 3*x[3] + 4*x[6] - 5*x[7] + 8*x[8] + 8*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
