"""hs104

Set:          N1, Hock-Schittkowski
Application:  optimal reactor design, no. 104 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  14 variables (0 integer), 6 equations, 6 slacks
Model:        8 variables, 6 constraints (0 equalities), 9 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; quadratic constraints; nonlinear
              constraints; functions: division powers
Reference:    3.9511632366, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs104.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(6, lb=0.1, ub=10))
    x.append(m.Var(3, lb=0.1, ub=10))
    x.append(m.Var(1, lb=0.1, ub=10))
    x.append(m.Var(0.5, lb=0.1, ub=10))
    x.append(m.Var(0.4, lb=0.1, ub=10))
    x.append(m.Var(0.2, lb=0.1, ub=10))
    x += [m.Var(6, lb=0.1, ub=10) for _ in range(2)]
    m.Equation(-(0.1*x[0]) - 0.0588*(x[6]*x[2]) >= -1)
    m.Equation(-(0.1*x[0]) - 0.1*x[1] - 0.0588*(x[7]*x[3]) >= -1)
    m.Equation(-(4*x[4]/x[6]) - 2/(x[4]**0.71*x[6]) - 0.0588*x[2]/x[4]**1.3 >= -1)
    m.Equation(-(4*x[5]/x[7]) - 2/(x[5]**0.71*x[7]) - 0.0588*x[3]/x[5]**1.3 >= -1)
    m.Equation(0.4*(x[0]**0.67*x[2]**(-0.67)) - x[0] - x[1] + 0.4*(x[1]**0.67*x[3]**(-0.67)) >= -9.9)
    m.Equation(0.4*(x[0]**0.67*x[2]**(-0.67)) - x[0] - x[1] + 0.4*(x[1]**0.67*x[3]**(-0.67)) <= -5.8)
    m.Minimize(0.4*(x[0]**0.67*x[2]**(-0.67)) - x[0] - x[1] + 0.4*(x[1]**0.67*x[3]**(-0.67)) + 10)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
