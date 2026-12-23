"""hs093

Set:          N1, Hock-Schittkowski
Application:  transformer design, no. 93 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  8 variables (0 integer), 2 equations, 2 slacks
Model:        6 variables, 2 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints
Reference:    135.075960718, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs093.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(5.54, lb=0))
    x.append(m.Var(4.4, lb=0))
    x.append(m.Var(12.02, lb=0))
    x.append(m.Var(11.82, lb=0))
    x.append(m.Var(0.702, lb=0))
    x.append(m.Var(0.852, lb=0))
    m.Equation(0.001*(x[0]*x[1]*x[2]*x[3]*x[4]*x[5]) >= 2.07)
    m.Equation(0.00062*(x[0]*x[3]*x[4]**2*(x[0] + x[1] + x[2]))
        + 0.00058*(x[1]*x[2]*x[5]**2*(x[0] + 1.57*x[1] + x[3])) <= 1)
    m.Minimize(0.0204*(x[0]*x[3]*(x[0] + x[1] + x[2])) + 0.0187*(x[1]*x[2]*(x[0] + 1.57*x[1] + x[3]))
        + 0.0607*(x[0]*x[3]*x[4]**2*(x[0] + x[1] + x[2]))
        + 0.0437*(x[1]*x[2]*x[5]**2*(x[0] + 1.57*x[1] + x[3])))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
