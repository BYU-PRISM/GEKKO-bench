"""hs054

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 54 in Hock-Schittkowski
Type:         QP, minimize
Solver size:  6 variables (0 integer), 1 equation, 0 slacks
Model:        6 variables, 1 constraint (1 equalities), 2 linear or quadratic nonzeros
Features:     convex; equality constraints only
Reference:    0.192857132872, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs054.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-0.5, lb=-1.25, ub=1.25))
    x.append(m.Var(0.5, lb=-11, ub=9))
    x.append(m.Var(0.2857142857142857, lb=-0.2857142857142857, ub=1.1428571428571428))
    x.append(m.Var(-0.16, lb=-0.2, ub=0.2))
    x.append(m.Var(0.04, lb=-20.019999999999996, ub=19.98))
    x.append(m.Var(-0.1, lb=-0.2, ub=0.2))
    m.Equation(x[0] + 0.5*x[1] == 0.45)
    m.Minimize(1.0416666666666667*x[0]**2 + 0.41666666666666674*(x[0]*x[1]) + 1.0416666666666667*x[1]**2 + x[2]**2
        + x[3]**2 + x[4]**2 + x[5]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
