"""gkocis

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  14 variables (3 integer), 8 equations, 3 slacks
Model:        11 variables, 8 constraints (5 equalities), 25 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; nonlinear constraints; functions: log
Reference:    -1.923098738, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       gkocis.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=5))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=1))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    m.Equation(x[5] - m.log(x[0] + 1) == 0)
    m.Equation(x[6] - 1.2*m.log(x[1] + 1) == 0)
    m.Equation(x[7] - 0.9*x[3] == 0)
    m.Equation(x[4] - x[3] + x[5] + x[6] == 0)
    m.Equation(x[2] - x[0] - x[1] == 0)
    m.Equation(x[3] - 5*x[8] <= 0)
    m.Equation(x[0] - 5*x[9] <= 0)
    m.Equation(x[1] - 5*x[10] <= 0)
    m.Minimize(1.8*x[2] + 7*x[4] + x[5] + 1.2*x[6] - 11*x[7] + 3.5*x[8] + x[9] + 1.5*x[10])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
