"""polak5

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear minmax problem in two variables
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 2 equations, 2 slacks
Model:        3 variables, 2 constraints (0 equalities), 3 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints
Reference:    49.9999992747, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       polak5.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.1) for _ in range(2)]
    x.append(m.Var(0))
    m.Equation(3*x[0]**2 - x[2] + 50*(x[0] - x[1]**4 - 1)**2 <= 0)
    m.Equation(3*x[0]**2 - x[2] + 50*(x[0] - x[1]**4 + 1)**2 <= 0)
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
