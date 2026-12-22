"""st_z

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  8 variables (0 integer), 5 equations, 5 slacks
Model:        3 variables, 5 constraints (0 equalities), 15 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    0.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       st_z.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0))
    m.Equation(x[0] + x[1] - x[2] <= 0)
    m.Equation(x[1] - x[0] - x[2] <= 0)
    m.Equation(12*x[0] + 5*x[1] + 12*x[2] <= 22.8)
    m.Equation(12*x[0] + 12*x[1] + 7*x[2] <= 17.1)
    m.Equation(x[1] - 6*x[0] + x[2] <= 1.9)
    m.Minimize(2*x[2] - x[0]**2 - x[1]**2 - x[2]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
