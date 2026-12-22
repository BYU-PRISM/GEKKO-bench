"""itest6

Set:          L2, Netlib infeasible LP
Application:  infeasible LP collected by J. Chinneck
Type:         LP, minimize
Solver size:  17 variables (0 integer), 11 equations, 9 slacks
Model:        8 variables, 11 constraints (2 equalities), 23 linear or quadratic nonzeros
Features:     infeasible
Reference:    infeasible (Netlib infeasible LP collection)
Checked:      model equals the source; infeasible, as the source
Source:       itest6.mps
Also in:      L5/infeas-itest6
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(8)]
    m.Equation(0.8*x[2] + x[3] <= 10000)
    m.Equation(x[0] <= 90000)
    m.Equation(2*x[5] - x[7] <= 10000)
    m.Equation(x[2] - x[1] >= 50000)
    m.Equation(x[3] - x[1] >= 87000)
    m.Equation(x[2] <= 50000)
    m.Equation(x[6] - 3*x[4] >= 10000)
    m.Equation(0.5*x[4] + 0.6*x[5] <= 300000)
    m.Equation(x[1] - 0.05*x[2] == 5000)
    m.Equation(x[1] - 0.04*x[2] - 0.05*x[3] == 4500)
    m.Equation(x[1] >= 80000)
    m.Minimize(x[1] + x[2] + x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
