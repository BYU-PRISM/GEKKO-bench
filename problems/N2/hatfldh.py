"""hatfldh

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  test problem from the OPTIMA user manual. This is a nonlinear objective with linear constraints
Type:         QP, minimize
Solver size:  11 variables (0 integer), 7 equations, 1 slack
Model:        4 variables, 7 constraints (6 equalities), 16 linear or quadratic nonzeros
Features:     nonconvex; two-sided rows
Reference:    -24.5000009707, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hatfldh.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1, lb=0, ub=5))
    x += [m.Var(5, lb=0, ub=5) for _ in range(2)]
    x.append(m.Var(1, lb=0, ub=5))
    r0 = m.Var(2.5, lb=2.5, ub=7.5)
    m.Equation(r0 == x[0] + x[1])
    r1 = m.Var(2.5, lb=2.5, ub=7.5)
    m.Equation(r1 == x[0] + x[2])
    r2 = m.Var(2.5, lb=2.5, ub=7.5)
    m.Equation(r2 == x[0] + x[3])
    r3 = m.Var(2, lb=2, ub=7)
    m.Equation(r3 == x[1] + x[2])
    r4 = m.Var(2, lb=2, ub=7)
    m.Equation(r4 == x[1] + x[3])
    r5 = m.Var(1.5, lb=1.5, ub=6.5)
    m.Equation(r5 == x[2] + x[3])
    m.Equation(x[0] + x[1] + x[2] + x[3] >= 5)
    m.Minimize(-(x[1]*x[3]) - x[0]*x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
