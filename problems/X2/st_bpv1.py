"""st_bpv1

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  8 variables (0 integer), 4 equations, 4 slacks
Model:        4 variables, 4 constraints (0 equalities), 8 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    10.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_bpv1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=27))
    x.append(m.Var(0, lb=0, ub=16))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    m.Equation(x[0] + 3*x[1] >= 30)
    m.Equation(2*x[0] + x[1] >= 20)
    m.Equation(x[3] - 1.6667*x[2] >= 10)
    m.Equation(x[2] + x[3] <= 15)
    m.Minimize(x[0]*x[2] + x[1]*x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
