"""polak4

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear minmax problem in two variables
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 3 equations, 3 slacks
Model:        3 variables, 3 constraints (0 equalities), 5 linear or quadratic nonzeros
Features:     convex; inequality constraints only; quadratic constraints
Reference:    -9.98574191992e-09, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       polak4.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.9))
    x.append(m.Var(0.1))
    x.append(m.Var(0))
    m.Equation(2*x[0]**2 - x[0] - x[2] + 2*x[1]**2 <= 1)
    m.Equation(0.01*x[0]**2 - x[2] + 0.01*x[1]**2 <= 0.01)
    m.Equation(100000*(x[0] - 2)**2 - x[2] + x[1]**2 <= 100000)
    m.Minimize(x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
