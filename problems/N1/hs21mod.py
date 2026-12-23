"""hs21mod

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 21 in Hock-Schittkowski
Type:         QP, minimize
Solver size:  14 variables (0 integer), 7 equations, 5 slacks
Model:        7 variables, 7 constraints (2 equalities), 8 linear or quadratic nonzeros
Features:     convex; two-sided rows
Reference:    -95.9600009009, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs21mod.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(-1) for _ in range(2)]
    x += [m.Var(0) for _ in range(5)]
    m.Equation(10*x[0] - x[1] >= 10)
    r0 = m.Var(2, lb=2, ub=50)
    m.Equation(r0 == x[0])
    r1 = m.Var(0, lb=-50, ub=50)
    m.Equation(r1 == x[1])
    m.Equation(x[2] <= 50)
    m.Equation(-x[3] <= -2)
    m.Equation(x[5] <= 0)
    m.Equation(-x[6] <= 0)
    m.Minimize(0.01*x[0]**2 + 0.01*x[2]**2 + 0.01*x[4]**2 + 0.01*x[5]**2 + x[1]**2 + x[3]**2 + x[6]**2 - 100)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
