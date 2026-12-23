"""ex4_1_1

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  univariate polynomial with several minima
Type:         NLP, minimize
Solver size:  1 variable (0 integer), 0 equations, 0 slacks
Model:        1 variable, 0 constraints (0 equalities), 1 linear or quadratic nonzero
Features:     convexity not established; bounds only
Reference:    -7.48731297381, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex4_1_1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(10, lb=-2, ub=11))
    m.Minimize(x[0]**6 - x[0] - 2.08*x[0]**5 + 0.4875*x[0]**4 + 7.1*x[0]**3 - 3.95*x[0]**2 + 0.1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
