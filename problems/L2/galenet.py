"""galenet

Set:          L2, Netlib infeasible LP
Application:  infeasible LP collected by J. Chinneck
Type:         LP, minimize
Solver size:  14 variables (0 integer), 8 equations, 6 slacks
Model:        8 variables, 8 constraints (2 equalities), 16 linear or quadratic nonzeros
Features:     infeasible; no objective (feasibility)
Reference:    infeasible (Netlib infeasible LP collection)
Checked:      model equals the source; infeasible, as the source
Source:       galenet.mps
Also in:      L5/infeas-galenet, M5/galenet
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=30))
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=10) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=2))
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(0, lb=0, ub=30))
    m.Equation(x[0] <= 20)
    m.Equation(x[1] + x[2] <= 20)
    m.Equation(x[3] <= 20)
    m.Equation(x[0] + x[1] - x[4] - x[5] == 0)
    m.Equation(x[2] + x[3] - x[6] - x[7] == 0)
    m.Equation(x[4] >= 10)
    m.Equation(x[5] + x[6] >= 20)
    m.Equation(x[7] >= 30)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
