"""stein9inf

Set:          M3, MIPLIB 2017 collection, easy part
Application:  Steiner triple covering
Type:         MILP, minimize
Solver size:  23 variables (9 integer), 14 equations, 14 slacks
Model:        9 variables, 14 constraints (0 equalities), 63 linear or quadratic nonzeros
Features:     infeasible; pure binary; inequality constraints only
Reference:    infeasible (MIPLIB 2017 .solu file)
Checked:      model equals the source; infeasible, as the source
Source:       stein9inf.mps.gz
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    m.Equation(x[1] + x[2] + x[3] >= 1)
    m.Equation(x[0] + x[2] + x[4] >= 1)
    m.Equation(x[0] + x[1] + x[5] >= 1)
    m.Equation(x[4] + x[5] + x[6] >= 1)
    m.Equation(x[3] + x[5] + x[7] >= 1)
    m.Equation(x[3] + x[4] + x[8] >= 1)
    m.Equation(x[0] + x[7] + x[8] >= 1)
    m.Equation(x[1] + x[6] + x[8] >= 1)
    m.Equation(x[2] + x[6] + x[7] >= 1)
    m.Equation(x[0] + x[3] + x[6] >= 1)
    m.Equation(x[1] + x[4] + x[7] >= 1)
    m.Equation(x[2] + x[5] + x[8] >= 1)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] >= 4)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] <= 4.5)
    m.Minimize(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
