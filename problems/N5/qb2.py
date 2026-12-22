"""qb2

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  3 variables (1 integer), 2 equations, 1 slack
Model:        1 variable, 2 constraints (1 equalities), 1 linear or quadratic nonzero
Features:     nonconvex; pure binary; quadratic constraints; two-sided rows
Reference:    0.160000000003, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       qb2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    m.Equation(x[0]*(1 - x[0]) <= 0)
    r0 = m.Var(0, lb=0, ub=1)
    m.Equation(r0 == x[0])
    m.Minimize((x[0] - 0.6)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
