"""hs113

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 113 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  18 variables (0 integer), 8 equations, 8 slacks
Model:        10 variables, 8 constraints (0 equalities), 23 linear or quadratic nonzeros
Features:     convex; inequality constraints only; quadratic constraints
Reference:    24.3062083115, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs113.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(2))
    x.append(m.Var(3))
    x.append(m.Var(5))
    x.append(m.Var(1))
    x.append(m.Var(6))
    x.append(m.Var(5))
    x.append(m.Var(2))
    x.append(m.Var(7))
    x.append(m.Var(3))
    x.append(m.Var(10))
    m.Equation(7*x[5] - 3*(x[0] - 2)**2 - 4*(x[1] - 3)**2 - 2*x[2]**2 >= -120)
    m.Equation(2*x[5] - 8*x[1] - 5*x[0]**2 - (x[2] - 6)**2 >= -40)
    m.Equation(x[6] - 0.5*(x[0] - 8)**2 - 2*(x[1] - 4)**2 - 3*x[3]**2 >= -30)
    m.Equation(6*x[6] - 14*x[3] - x[0]**2 - 2*(x[1] - 2)**2 + 2*(x[0]*x[1]) >= 0)
    m.Equation(3*x[0] - 6*x[1] + 7*x[9] - 12*(x[4] - 8)**2 >= 0)
    m.Equation(3*x[7] - 4*x[0] - 5*x[1] - 9*x[8] >= -105)
    m.Equation(8*x[1] - 10*x[0] + 17*x[7] - 2*x[8] >= 0)
    m.Equation(8*x[0] - 2*x[1] - 5*x[4] + 2*x[9] >= -12)
    m.Minimize(x[0]**2 - 14*x[0] - 16*x[1] + x[1]**2 + x[0]*x[1] + (x[2] - 10)**2 + 4*(x[5] - 5)**2 + (x[3] - 3)**2
        + 2*(x[6] - 1)**2 + 5*x[7]**2 + 7*(x[8] - 11)**2 + 2*(x[4] - 10)**2 + (x[9] - 7)**2 + 45)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
