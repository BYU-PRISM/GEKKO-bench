"""cantilvr

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Computation of a minimum weight cantilever consisting of 5 sections of square shaped tube of
              given thickness
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 1 equation, 1 slack
Model:        5 variables, 1 constraint (0 equalities), 5 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions:
              division
Reference:    1.33995635598, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       cantilvr.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1, lb=1e-06) for _ in range(5)]
    m.Equation(61/x[0]**3 + 37/x[1]**3 + 19/x[2]**3 + 7/x[3]**3 + 1/x[4]**3 <= 1)
    m.Minimize(0.0624*x[0] + 0.0624*x[1] + 0.0624*x[2] + 0.0624*x[3] + 0.0624*x[4])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
