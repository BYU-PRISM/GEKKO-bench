"""itest2

Set:          L2, Netlib infeasible LP
Application:  infeasible LP collected by J. Chinneck
Type:         LP, minimize
Solver size:  13 variables (0 integer), 9 equations, 9 slacks
Model:        4 variables, 9 constraints (0 equalities), 17 linear or quadratic nonzeros
Features:     infeasible; inequality constraints only; no objective (feasibility)
Reference:    infeasible (Netlib infeasible LP collection)
Checked:      model equals the source; infeasible, as the source
Source:       itest2.mps
Also in:      L5/infeas-itest2
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(4)]
    m.Equation(x[1] - 0.5*x[0] >= 0.5)
    m.Equation(2*x[0] - x[1] >= 3)
    m.Equation(3*x[0] + x[1] <= 6)
    m.Equation(x[3] <= 2)
    m.Equation(3*x[2] - x[3] <= 2)
    m.Equation(x[2] >= 5)
    m.Equation(x[0] + x[3] <= 10)
    m.Equation(x[0] + 2*x[1] + x[2] <= 14)
    m.Equation(x[1] + x[2] >= 1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
