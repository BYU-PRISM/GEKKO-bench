"""st_bsj4

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  10 variables (0 integer), 4 equations, 4 slacks
Model:        6 variables, 4 constraints (0 equalities), 16 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -70262.05, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       st_bsj4.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=99) for _ in range(6)]
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] <= 500)
    m.Equation(x[0] + 3*x[1] + 6*x[2] + 2*x[3] >= 50)
    m.Equation(3*x[4] + 4*x[5] >= 50)
    m.Equation(x[2] + 2*x[3] + 3*x[4] + x[5] <= 350)
    m.Minimize(10.5*x[0] - 1.5*x[0]**2 - x[1]**2 - 3.95*x[1] - x[2]**2 + 3*x[2] - 2*x[3]**2 + 5*x[3] - x[4]**2
        + 1.5*x[4] - 2.5*x[5]**2 - 1.5*x[5])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
