"""st_e13

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  4 variables (1 integer), 2 equations, 2 slacks
Model:        2 variables, 2 constraints (0 equalities), 5 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; inequality constraints only; quadratic constraints
Reference:    2.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       st_e13.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=1.6))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    m.Equation(-x[1] - x[0]**2 <= -1.25)
    m.Equation(x[0] + x[1] <= 1.6)
    m.Minimize(2*x[0] + x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
