"""ex2_1_4

Set:          X2, MINLPLib
Application:  concave or indefinite QP (Floudas and Pardalos test set)
Type:         QP, minimize
Solver size:  11 variables (0 integer), 5 equations, 5 slacks
Model:        6 variables, 5 constraints (0 equalities), 35 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -11.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex2_1_4.nl
Also in:      N5/ex2_1_4
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=1))
    x.append(m.Var(6, lb=0))
    x.append(m.Var(0, lb=0))
    x += [m.Var(1, lb=0, ub=1) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=2))
    m.Equation(x[0] + 2*x[1] + 8*x[2] + x[3] + 3*x[4] + 5*x[5] <= 16)
    m.Equation(2*x[3] - 8*x[0] - 4*x[1] - 2*x[2] + 4*x[4] - x[5] <= -1)
    m.Equation(2*x[0] + 0.5*x[1] + 0.2*x[2] - 3*x[3] - x[4] - 4*x[5] <= 24)
    m.Equation(0.2*x[0] + 2*x[1] + 0.1*x[2] - 4*x[3] + 2*x[4] + 2*x[5] <= 12)
    m.Equation(2*x[2] - 0.1*x[0] - 0.5*x[1] + 5*x[3] - 5*x[4] + 3*x[5] <= 3)
    m.Minimize(6.5*x[0] - x[1] - 2*x[2] - 3*x[3] - 2*x[4] - x[5] - 0.5*(x[0]*x[0]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
