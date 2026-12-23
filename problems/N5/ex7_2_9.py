"""ex7_2_9

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  generalized geometric programming
Type:         NLP, minimize
Solver size:  17 variables (0 integer), 7 equations, 7 slacks
Model:        10 variables, 7 constraints (0 equalities), 4 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions:
              division powers
Reference:    1.143621305, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex7_2_9.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.01, lb=0.01, ub=15) for _ in range(10)]
    m.Equation(x[4]/x[2]/x[3]**1.5/x[0]/x[5] + 5*(x[4]*x[5]**1.2)/x[2]/x[3] <= 1)
    m.Equation(10/x[4] - x[2]/x[4] <= 1)
    m.Equation(x[8]/x[6]/x[7]**1.5/x[1]/x[9] + 5*(x[8]*x[9]**1.2)/x[6]/x[7] <= 1)
    m.Equation(x[7]/x[3] + x[8]/x[3] <= 1)
    m.Equation(x[2]/x[8] - x[6]/x[8] <= 1)
    m.Equation(0.05*x[3] + 0.05*x[4] <= 1)
    m.Equation(x[9] <= 0.1)
    m.Minimize(x[6] + 0.4*x[0]**0.67 + 0.4*x[1]**0.67)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
