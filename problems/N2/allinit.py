"""allinit

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  problem with "all in it". Intended to verify that changes to LANCELOT are safe
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 3 equations, 1 slack
Model:        4 variables, 3 constraints (2 equalities), 5 linear or quadratic nonzeros
Features:     convexity not established; functions: trigonometric; two-sided rows
Reference:    16.7059681528, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       allinit.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(4)]
    m.Equation(x[1] >= 1)
    r0 = m.Var(0, lb=-10000000000, ub=1)
    m.Equation(r0 == x[2])
    m.Equation(x[3] == 2)
    m.Minimize(x[2] + x[3] + x[0]**2 + x[1]**2 + (x[2] + x[3])**2 + m.sin(x[2])**2 + x[0]**2*x[1]**2 + m.sin(x[2])**2
        + (x[3] - 1)**2 + (x[1]**2)**2 + (x[2]**2 + (x[3] + x[0])**2)**2
        + (x[0] + m.sin(x[3])**2 + x[1]**2*x[2]**2 - 4)**2 + m.sin(x[3])**4 - 4)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
