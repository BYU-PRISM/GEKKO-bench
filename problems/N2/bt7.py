"""bt7

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 3 equations, 0 slacks
Model:        5 variables, 3 constraints (3 equalities), 2 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; quadratic constraints
Reference:    306.499999202, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       bt7.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-2))
    x += [m.Var(1) for _ in range(4)]
    m.Equation(x[0]*x[1] - x[2]**2 == 1)
    m.Equation(x[0] + x[1]**2 - x[3]**2 == 0)
    m.Equation(x[0] + x[4]**2 == 0.5)
    m.Minimize(100*(x[1] - x[0]**2)**2 + (x[0] - 1)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
