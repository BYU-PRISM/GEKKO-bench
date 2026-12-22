"""ex7_2_7

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  generalized geometric programming
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 2 equations, 2 slacks
Model:        4 variables, 2 constraints (0 equalities), 2 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; quadratic constraints; nonlinear
              constraints; functions: division powers
Reference:    -5.7398242527, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex7_2_7.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.1, lb=0.1, ub=10) for _ in range(4)]
    m.Equation(0.1*x[3] + 0.05882*(x[0]*x[2]) <= 1)
    m.Equation(4*x[1]/x[2] + 2/(x[1]**0.71*x[2]) + 0.05882*x[0]/x[1]**1.3 <= 1)
    m.Minimize(0.4*x[3]**0.67/x[0]**0.67 - x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
