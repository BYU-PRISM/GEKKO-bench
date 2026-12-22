"""twobars

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Structureal analysis of the simplest two bar scheme. The structure has the following simple
              symmetric shape
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 2 equations, 2 slacks
Model:        2 variables, 2 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions: sqrt
              division
Reference:    1.50865074474, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       twobars.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1, lb=0.2, ub=4))
    x.append(m.Var(1, lb=0.1, ub=1.6))
    m.Equation(-(0.124*(m.sqrt(x[1]*x[1] + 1)*(8/x[0] + 1/(x[0]*x[1])))) >= -1)
    m.Equation(-(0.124*(m.sqrt(x[1]*x[1] + 1)*(8/x[0] - 1/(x[0]*x[1])))) >= -1)
    m.Minimize(x[0]*m.sqrt(x[1]*x[1] + 1))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
