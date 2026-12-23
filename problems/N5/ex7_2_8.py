"""ex7_2_8

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  generalized geometric programming
Type:         NLP, minimize
Solver size:  12 variables (0 integer), 4 equations, 4 slacks
Model:        8 variables, 4 constraints (0 equalities), 5 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; quadratic constraints; nonlinear
              constraints; functions: division powers
Reference:    -6.08198988544, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex7_2_8.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.01, lb=0.01, ub=10) for _ in range(8)]
    m.Equation(0.1*x[6] + 0.0588*(x[0]*x[3]) <= 1)
    m.Equation(0.1*x[6] + 0.1*x[7] + 0.0588*(x[1]*x[5]) <= 1)
    m.Equation(4*x[2]/x[3] + 2/(x[2]**0.71*x[3]) + 0.0588*x[0]/x[2]**1.3 <= 1)
    m.Equation(4*x[4]/x[5] + 2/(x[4]**0.71*x[5]) + 0.0588*(x[4]**1.3*x[1]) <= 1)
    m.Minimize(0.4*x[6]**0.67/x[0]**0.67 - x[6] - x[7] + 0.4*x[7]**0.67/x[1]**0.67)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
