"""st_qpc-m1

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  10 variables (0 integer), 5 equations, 5 slacks
Model:        5 variables, 5 constraints (0 equalities), 21 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -473.7777778, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_qpc-m1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(5)]
    m.Equation(x[0] + x[1] + 2*x[2] + x[3] + x[4] >= 10)
    m.Equation(2*x[0] + 3*x[1] + x[4] >= 8)
    m.Equation(x[1] + 4*x[2] - x[3] + 2*x[4] >= 12)
    m.Equation(8*x[0] - x[1] - x[2] + 6*x[3] >= 20)
    m.Equation(-(2*x[0]) - x[1] - 3*x[2] - x[3] - x[4] >= -30)
    m.Minimize(10*x[0] - 0.34*(x[0]*x[0]) - 0.28*(x[0]*x[1]) + 10*x[1] - 0.22*(x[0]*x[2]) + 10*x[2] - 0.24*(x[0]*x[3])
        + 10*x[3] - 0.51*(x[0]*x[4]) + 10*x[4] - 0.28*(x[1]*x[0]) - 0.34*(x[1]*x[1]) - 0.23*(x[1]*x[2])
        - 0.24*(x[1]*x[3]) - 0.45*(x[1]*x[4]) - 0.22*(x[2]*x[0]) - 0.23*(x[2]*x[1]) - 0.35*(x[2]*x[2])
        - 0.22*(x[2]*x[3]) - 0.34*(x[2]*x[4]) - 0.24*(x[3]*x[0]) - 0.24*(x[3]*x[1]) - 0.22*(x[3]*x[2])
        - 0.2*(x[3]*x[3]) - 0.38*(x[3]*x[4]) - 0.51*(x[4]*x[0]) - 0.45*(x[4]*x[1]) - 0.34*(x[4]*x[2])
        - 0.38*(x[4]*x[3]) - 0.99*(x[4]*x[4]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
