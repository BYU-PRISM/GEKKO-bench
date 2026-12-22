"""st_testgr1

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MIQP, minimize
Solver size:  15 variables (10 integer), 5 equations, 5 slacks
Model:        10 variables, 5 constraints (0 equalities), 41 linear or quadratic nonzeros
Features:     convex; pure integer; inequality constraints only
Reference:    -12.8116, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_testgr1.nl
Also in:      X1/st_testgr1, X3/st_testgr1
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=100, integer=integer) for _ in range(10)]
    m.Equation(8*x[0] + 7*x[1] + 9*x[2] + 9*x[4] + 8*x[5] + 2*x[6] + 4*x[8] + x[9] <= 530)
    m.Equation(3*x[0] + 4*x[1] + 6*x[2] + 9*x[3] + 6*x[5] + 9*x[6] + x[7] + x[9] <= 395)
    m.Equation(2*x[1] + x[2] + 5*x[3] + 5*x[4] + 7*x[6] + 4*x[7] + 2*x[8] <= 350)
    m.Equation(5*x[0] + 7*x[2] + x[3] + 7*x[4] + 5*x[5] + 7*x[7] + 9*x[8] + 5*x[9] <= 405)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] <= 200)
    m.Minimize(0.00055*(x[0]*x[0]) - 0.0583*x[0] + 0.0019*(x[1]*x[1]) + 0.2318*x[1] + 0.0002*(x[2]*x[2]) - 0.0108*x[2]
        + 0.00095*(x[3]*x[3]) + 0.1634*x[3] + 0.0046*(x[4]*x[4]) - 0.138*x[4] + 0.0035*(x[5]*x[5])
        + 0.357*x[5] + 0.00315*(x[6]*x[6]) - 0.1953*x[6] + 0.00475*(x[7]*x[7]) - 0.361*x[7]
        + 0.0048*(x[8]*x[8]) + 0.1824*x[8] + 0.003*(x[9]*x[9]) - 0.162*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
