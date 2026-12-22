"""small_mip

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  12 variables (2 integer), 5 equations, 2 slacks
Model:        8 variables, 5 constraints (3 equalities), 17 linear or quadratic nonzeros
Features:     mixed binary; two-sided rows
Reference:    3.23684210526, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       small_mip.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(2.5, lb=2.5))
    x.append(m.Var(0, lb=0, ub=4.1))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0.5, lb=0.5, ub=4))
    x += [m.Var(0, lb=0) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=4.3))
    m.Equation(3*x[0] + x[1] - 2*x[3] - x[4] - x[7] >= 2.5)
    m.Equation(2*x[1] + 1.1*x[2] <= 2.1)
    m.Equation(x[2] + x[5] == 4)
    r0 = m.Var(1.8, lb=1.8, ub=5)
    m.Equation(r0 == 2.8*x[3] - 1.2*x[6])
    r1 = m.Var(3, lb=3, ub=15)
    m.Equation(r1 == 5.6*x[0] + x[4] + 1.9*x[7])
    m.Minimize(x[0] + 2*x[4] - x[7])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
