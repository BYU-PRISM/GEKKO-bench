"""ej

Set:          M3, MIPLIB 2017 collection, easy part
Application:  application not documented by the source
Type:         MILP, minimize
Solver size:  3 variables (3 integer), 1 equation, 0 slacks
Model:        3 variables, 1 constraint (1 equalities), 4 linear or quadratic nonzeros
Features:     pure integer; equality constraints only
Reference:    25508.0, optimal (MIPLIB 2017 .solu file)
Checked:      model equals the source; not solved in the time limit
Source:       ej.mps.gz
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(1, lb=1, integer=integer))
    x += [m.Var(0, lb=0, integer=integer) for _ in range(2)]
    m.Equation(31013*x[0] - 41014*x[1] - 51015*x[2] == 0)
    m.Minimize(x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
