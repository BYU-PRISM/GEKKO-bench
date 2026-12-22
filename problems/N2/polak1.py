"""polak1

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear minmax problem in two variables
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 2 equations, 2 slacks
Model:        3 variables, 2 constraints (0 equalities), 3 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions: exp
Reference:    2.71828181848, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       polak1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(50))
    x.append(m.Var(0.05))
    x.append(m.Var(0))
    m.Equation(m.exp(0.001*x[0]**2 + (x[1] - 1)**2) - x[2] <= 0)
    m.Equation(m.exp(0.001*x[0]**2 + (x[1] + 1)**2) - x[2] <= 0)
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
