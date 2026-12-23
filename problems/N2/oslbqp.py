"""oslbqp

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  16 variables (0 integer), 8 equations, 5 slacks
Model:        8 variables, 8 constraints (3 equalities), 11 linear or quadratic nonzeros
Features:     convex; two-sided rows
Reference:    6.24999996751, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       oslbqp.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.5) for _ in range(8)]
    m.Equation(-x[0] <= -2.5)
    r0 = m.Var(0, lb=0, ub=4.1)
    m.Equation(r0 == x[1])
    m.Equation(-x[2] <= 0)
    m.Equation(-x[3] <= 0)
    r1 = m.Var(0.5, lb=0.5, ub=4)
    m.Equation(r1 == x[4])
    m.Equation(-x[5] <= 0)
    m.Equation(-x[6] <= 0)
    r2 = m.Var(0, lb=0, ub=4.3)
    m.Equation(r2 == x[7])
    m.Minimize(x[0] + 2*x[4] - x[7] + 0.5*x[0]**2 + 0.5*x[1]**2 + 0.5*x[2]**2 + 0.5*x[3]**2 + 0.5*x[4]**2
        + 0.5*x[5]**2 + 0.5*x[6]**2 + 0.5*x[7]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
