"""hs101

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 101 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  13 variables (0 integer), 6 equations, 6 slacks
Model:        7 variables, 6 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions: sqrt
              division powers
Reference:    1809.76468224, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs101.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(6, lb=0.1, ub=10) for _ in range(6)]
    x.append(m.Var(6, lb=0.001, ub=10))
    m.Equation(-(0.5*(m.sqrt(x[0])*x[6])/(x[2]*x[5]**2)) - 0.7*(x[0]**3*x[1]*x[5]*m.sqrt(x[6]))/x[2]**2
        - 0.2*(x[2]*x[5]**0.6666666666666666*x[6]**0.25)/(x[1]*m.sqrt(x[3])) >= -1)
    m.Equation(-(1.3*(x[1]*x[5])/(m.sqrt(x[0])*x[2]*x[4])) - 0.8*(x[2]*x[5]**2)/(x[3]*x[4])
        - 3.1*(m.sqrt(x[1])*x[5]**0.3333333333333333)/(x[0]*x[3]**2*x[4]) >= -1)
    m.Equation(-(2*(x[0]*x[4]*x[6]**0.3333333333333333)/(x[2]**1.5*x[5]))
        - 0.1*(x[1]*x[4])/(m.sqrt(x[2])*x[5]*m.sqrt(x[6])) - x[1]*m.sqrt(x[2])*x[4]/x[0]
        - 0.65*(x[2]*x[4]*x[6])/(x[1]**2*x[5]) >= -1)
    m.Equation(-(0.2*(x[1]*m.sqrt(x[4])*x[6]**0.3333333333333333)/(x[0]**2*x[3]))
        - 0.3*(m.sqrt(x[0])*x[1]**2*x[2]*x[3]**0.3333333333333333*x[6]**0.25)/x[4]**0.6666666666666666
        - 0.4*(x[2]*x[4]*x[6]**0.75)/(x[0]**3*x[1]**2) - 0.5*(x[3]*m.sqrt(x[6]))/x[2]**2 >= -1)
    m.Equation(10*(x[0]*x[3]**2*x[6]**(-0.25))/(x[1]*x[5]**3) + 15*(x[2]*x[3])/(x[0]*x[1]**2*x[4]*m.sqrt(x[6]))
        + 20*(x[1]*x[5])/(x[0]**2*x[3]*x[4]**2) + 25*(x[0]**2*x[1]**2*m.sqrt(x[4])*x[6])/(x[2]*x[5]**2) >= 100)
    m.Equation(10*(x[0]*x[3]**2*x[6]**(-0.25))/(x[1]*x[5]**3) + 15*(x[2]*x[3])/(x[0]*x[1]**2*x[4]*m.sqrt(x[6]))
        + 20*(x[1]*x[5])/(x[0]**2*x[3]*x[4]**2) + 25*(x[0]**2*x[1]**2*m.sqrt(x[4])*x[6])/(x[2]*x[5]**2) <= 3000)
    m.Minimize(10*(x[0]*x[3]**2*x[6]**(-0.25))/(x[1]*x[5]**3) + 15*(x[2]*x[3])/(x[0]*x[1]**2*x[4]*m.sqrt(x[6]))
        + 20*(x[1]*x[5])/(x[0]**2*x[3]*x[4]**2) + 25*(x[0]**2*x[1]**2*m.sqrt(x[4])*x[6])/(x[2]*x[5]**2))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
