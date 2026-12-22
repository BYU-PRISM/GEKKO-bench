"""lewispol

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Adrian Lewis Polynomial Problem, The problem is a transformation of a number theory integer
              programming problem
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 9 equations, 0 slacks
Model:        6 variables, 9 constraints (9 equalities), 21 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; nonlinear constraints
Reference:    2.99999997145, optimal (SCIP on the source file)
Checked:      model equals the source; not solved in the time limit
Source:       lewispol.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-1, lb=-10, ub=10))
    x += [m.Var(1, lb=-10, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=-10, ub=10))
    x.append(m.Var(1, lb=-10, ub=10))
    x.append(m.Var(-1, lb=-10, ub=10))
    m.Equation(0.0001*x[0]**3 - 0.0001*x[0] == 0)
    m.Equation(0.0001*x[1]**3 - 0.0001*x[1] == 0)
    m.Equation(0.0001*x[2]**3 - 0.0001*x[2] == 0)
    m.Equation(0.0001*x[3]**3 - 0.0001*x[3] == 0)
    m.Equation(0.0001*x[4]**3 - 0.0001*x[4] == 0)
    m.Equation(0.0001*x[5]**3 - 0.0001*x[5] == 0)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] == -1)
    m.Equation(x[1] + 2*x[2] + 3*x[3] + 4*x[4] + 5*x[5] == -6)
    m.Equation(4*x[2] + 9*x[3] + 16*x[4] + 25*x[5] == -30)
    m.Minimize(x[0]**2 + x[1]**2 + x[2]**2 + x[3]**2 + x[4]**2 + x[5]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
