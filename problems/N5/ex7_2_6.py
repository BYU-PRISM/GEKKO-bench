"""ex7_2_6

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  generalized geometric programming
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 1 equation, 1 slack
Model:        3 variables, 1 constraint (0 equalities), 2 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions:
              division
Reference:    -83.249805085, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex7_2_6.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1, lb=1, ub=100) for _ in range(3)]
    m.Equation(0.01*x[0] + 0.01*x[1]/x[2] + 0.0005*(x[0]*x[2]) <= 1)
    m.Minimize(0.5*x[0]/x[1] - x[0] - 5/x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
