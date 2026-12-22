"""st_e02

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 3 equations, 0 slacks
Model:        3 variables, 3 constraints (3 equalities), 4 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    201.1593341, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       st_e02.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=9.422))
    x.append(m.Var(0, lb=0, ub=5.9023))
    x.append(m.Var(0, lb=0, ub=267.417085245))
    m.Equation(30*x[0] - x[2] - 6*(x[0]*x[0]) == -250)
    m.Equation(20*x[1] - x[2] - 12*(x[1]*x[1]) == -300)
    m.Equation(0.5*(x[0] + x[1])**2 - x[2] == -150)
    m.Minimize(x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
