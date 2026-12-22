"""ex4_1_9

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  univariate polynomial with several minima
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 2 equations, 2 slacks
Model:        2 variables, 2 constraints (0 equalities), 5 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints
Reference:    -5.50801353379, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex4_1_9.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(2.3295, lb=0, ub=3))
    x.append(m.Var(3.17846, lb=0, ub=4))
    m.Equation(x[1] + 8*x[0]**3 - 2*x[0]**4 - 8*x[0]**2 <= 2)
    m.Equation(96*x[0] + x[1] + 32*x[0]**3 - 4*x[0]**4 - 88*x[0]**2 <= 36)
    m.Minimize(-x[0] - x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
