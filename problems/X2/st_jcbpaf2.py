"""st_jcbpaf2

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  23 variables (0 integer), 13 equations, 13 slacks
Model:        10 variables, 13 constraints (0 equalities), 105 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -794.855914, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       st_jcbpaf2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=100) for _ in range(10)]
    m.Equation(x[0] + 7*x[1] + 5*x[2] + 5*x[3] - 6*x[5] - 3*x[6] - 3*x[7] + 5*x[8] - 7*x[9] <= 80)
    m.Equation(3*x[1] - 3*x[0] + 8*x[2] + 7*x[3] - 9*x[4] - 7*x[5] - 9*x[6] + 8*x[8] - 7*x[9] <= 57)
    m.Equation(x[0] + x[2] + 3*x[3] + 8*x[4] + 9*x[5] + 9*x[7] - 7*x[8] - 8*x[9] <= 92)
    m.Equation(2*x[2] - x[0] - 2*x[1] + 9*x[4] + 5*x[5] - 3*x[6] + x[7] - x[8] - 5*x[9] <= 55)
    m.Equation(8*x[1] - 5*x[0] - 8*x[2] + 3*x[4] + 4*x[6] - 5*x[7] - 2*x[8] + 9*x[9] <= 76)
    m.Equation(4*x[0] - x[1] + 6*x[2] - 4*x[3] - 7*x[4] - 8*x[5] - 7*x[6] + 6*x[7] - 2*x[8] - 9*x[9] <= 14)
    m.Equation(7*x[1] + 4*x[2] + 9*x[4] - 6*x[7] - 5*x[8] - 5*x[9] <= 47)
    m.Equation(7*x[3] - 5*x[0] - x[1] - x[4] + 2*x[5] + 5*x[6] - 8*x[7] - 5*x[8] + 2*x[9] <= 51)
    m.Equation(2*x[4] - 4*x[0] - 7*x[1] - 9*x[3] + 6*x[5] - 9*x[6] + x[7] - 5*x[8] <= 36)
    m.Equation(6*x[1] - 2*x[0] + 8*x[3] - 6*x[4] + 8*x[5] + 8*x[6] + 5*x[7] + 2*x[8] - 7*x[9] <= 92)
    m.Equation(x[0] + x[1] + x[2] - 2*x[3] + x[4] + x[5] + x[6] + 4*x[7] + x[8] + 3*x[9] <= 200)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] >= 1)
    m.Equation(x[5] + x[6] + x[7] + x[8] + x[9] >= 2)
    m.Minimize(x[0]*x[5] - x[0] - x[5] + x[1]*x[6] - 2*x[1] - 2*x[6] + x[2]*x[7] - 3*x[2] - 3*x[7] + x[3]*x[8]
        - 4*x[3] - 4*x[8] + x[4]*x[9] - 5*x[4] - 5*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
