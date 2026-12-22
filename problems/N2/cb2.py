"""cb2

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear minmax problem
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 3 equations, 3 slacks
Model:        3 variables, 3 constraints (0 equalities), 4 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; quadratic constraints; nonlinear
              constraints; functions: exp
Reference:    1.95222444251, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       cb2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(2) for _ in range(2)]
    x.append(m.Var(1))
    m.Equation(x[2] - x[1]**4 - x[0]**2 >= 0)
    m.Equation(x[2] - (2 - x[1])**2 - (2 - x[0])**2 >= 0)
    m.Equation(x[2] - 2*m.exp(x[1] - x[0]) >= 0)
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
