"""fletcher

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  problem found in Fletcher's book. The problem is to find the least area of a right-angled
              triangle which contains a circle of unit radius
Type:         NLP, minimize
Solver size:  8 variables (0 integer), 5 equations, 4 slacks
Model:        4 variables, 5 constraints (1 equalities), 7 linear or quadratic nonzeros
Features:     nonconvex; nonlinear constraints; functions: division
Reference:    11.6568499352, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       fletcher.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(4)]
    m.Equation((x[0]*x[2] + x[1]*x[3])**2/(x[0]**2 + x[1]**2) - x[2]**2 - x[3]**2 == -1)
    m.Equation(x[0] - x[2] >= 1)
    m.Equation(x[1] - x[3] >= 1)
    m.Equation(x[2] - x[3] >= 0)
    m.Equation(x[3] >= 1)
    m.Minimize(x[0]*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
