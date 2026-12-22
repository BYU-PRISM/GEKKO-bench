"""st_bpaf1a

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  20 variables (0 integer), 10 equations, 10 slacks
Model:        10 variables, 10 constraints (0 equalities), 45 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -45.37971014, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_bpaf1a.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=20) for _ in range(10)]
    m.Equation(7*x[3] - 8*x[0] - 6*x[2] - 7*x[4] <= 1)
    m.Equation(2*x[1] - 6*x[0] - 3*x[2] + 9*x[3] - 3*x[4] <= 3)
    m.Equation(6*x[0] - 7*x[2] - 8*x[3] + 2*x[4] <= 5)
    m.Equation(x[1] - x[0] - 8*x[2] - 7*x[3] - 5*x[4] <= 4)
    m.Equation(4*x[0] - 7*x[1] + 4*x[2] + 5*x[3] + x[4] <= 0)
    m.Equation(5*x[6] - 4*x[7] + 9*x[8] - 7*x[9] <= 0)
    m.Equation(7*x[5] + 4*x[6] + 3*x[7] + 7*x[8] + 5*x[9] <= 7)
    m.Equation(6*x[5] + x[6] - 8*x[7] + 8*x[8] <= 3)
    m.Equation(2*x[6] - 3*x[5] + 7*x[7] + x[9] <= 6)
    m.Equation(8*x[7] - 2*x[5] - 3*x[6] + 5*x[8] - 2*x[9] <= 2)
    m.Minimize(x[0]*x[5] + 2*x[0] + 3*x[5] + x[1]*x[6] - 4*x[1] - x[6] + x[2]*x[7] + 8*x[2] - 2*x[7] + x[3]*x[8]
        + 4*x[3] - 4*x[8] + x[4]*x[9] + 9*x[4] + 5*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
