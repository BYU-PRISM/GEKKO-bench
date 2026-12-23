"""camel1u

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  standard test function
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 1 equation, 1 slack
Model:        2 variables, 1 constraint (0 equalities), 2 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only
Reference:    -1.03162909858, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       camel1u.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1, lb=-5, ub=5) for _ in range(2)]
    m.Equation(x[0] - x[1] >= 0)
    m.Minimize(4*x[0]**2 - 2.1*x[0]**4 + 0.3333333333333333*x[0]**6 + x[0]*x[1] - 4*x[1]**2 + 4*x[1]**4)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
