"""st_test6

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MIQP, minimize
Solver size:  15 variables (10 integer), 5 equations, 5 slacks
Model:        10 variables, 5 constraints (0 equalities), 46 linear or quadratic nonzeros
Features:     convex; pure binary; inequality constraints only
Reference:    471.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       st_test6.nl
Also in:      X1/st_test6, X3/st_test6
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    m.Equation(-(2*x[0]) - 6*x[1] - x[2] - 3*x[4] - 3*x[5] - 2*x[6] - 6*x[7] - 2*x[8] - 2*x[9] <= -4)
    m.Equation(6*x[0] - 5*x[1] + 8*x[2] - 3*x[3] + x[5] + 3*x[6] + 8*x[7] + 9*x[8] - 3*x[9] <= 22)
    m.Equation(6*x[1] - 5*x[0] + 5*x[2] + 3*x[3] + 8*x[4] - 8*x[5] + 9*x[6] + 2*x[7] - 9*x[9] <= -6)
    m.Equation(9*x[0] + 5*x[1] - 9*x[3] + x[4] - 8*x[5] + 3*x[6] - 9*x[7] - 9*x[8] - 3*x[9] <= -23)
    m.Equation(7*x[1] - 8*x[0] - 4*x[2] - 5*x[3] - 9*x[4] + x[5] - 7*x[6] - x[7] + 3*x[8] - 2*x[9] <= -12)
    m.Minimize(50*(x[0]*x[0]) + 48*x[0] + 50*(x[1]*x[1]) + 42*x[1] + 50*(x[2]*x[2]) + 48*x[2] + 50*(x[3]*x[3])
        + 45*x[3] + 50*(x[4]*x[4]) + 44*x[4] + 50*(x[5]*x[5]) + 41*x[5] + 50*(x[6]*x[6]) + 47*x[6]
        + 50*(x[7]*x[7]) + 42*x[7] + 50*(x[8]*x[8]) + 45*x[8] + 50*(x[9]*x[9]) + 46*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
