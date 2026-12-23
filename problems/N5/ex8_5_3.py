"""ex8_5_3

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  phase stability with an equation of state
Type:         NLP, minimize
Solver size:  7 variables (0 integer), 6 equations, 2 slacks
Model:        5 variables, 6 constraints (4 equalities), 12 linear or quadratic nonzeros
Features:     convexity not established; quadratic constraints; nonlinear constraints; functions: log division
Reference:    -0.00413970237548, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex8_5_3.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.5, lb=0) for _ in range(2)]
    x.append(m.Var(2, lb=0))
    x.append(m.Var(0))
    x.append(m.Var(1, lb=0))
    m.Equation(x[2]**3 - x[2]**2 + (x[3] - x[4]**2 - x[4])*x[2] - x[3]*x[4] == 0)
    m.Equation(x[3] - 1.04633*(x[0]*x[0]) - 0.579822*(x[0]*x[1]) - 0.579822*(x[1]*x[0]) - 0.379615*(x[1]*x[1]) == 0)
    m.Equation(x[4] - 0.0771517*x[0] - 0.0765784*x[1] == 0)
    m.Equation(x[0] + x[1] == 1)
    m.Equation(x[2] - x[4] >= 0)
    m.Equation(x[0] >= 0.05)
    m.Minimize(5.0464317551216*x[0] + 0.366877055769689*x[1] + x[2] + x[0]*m.log(x[0]) + x[1]*m.log(x[1])
        - m.log(x[2] - x[4]) - x[3]*m.log(x[4]/x[2] + 1)/x[4] - 1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
