"""st_e42

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  7 variables (0 integer), 2 equations, 0 slacks
Model:        7 variables, 2 constraints (2 equalities), 6 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    18.7842, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_e42.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=1))
    x += [m.Var(0, lb=-1, ub=1) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=3))
    x += [m.Var(0, lb=0) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=1))
    m.Equation(x[5] - x[4] - 6.6425*x[6] + 51.5712*(x[0]*x[1]) + 20.7324*x[0] - 25.7856*x[1] + 14.9251*(x[0]*x[3])
        - 22.2988*x[3] - 10.1409*(x[2]*x[3]) + 42.3401*x[2] == -72.82)
    m.Equation(x[0] == 1)
    m.Minimize(x[4] + x[5])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
