"""hs097

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 97 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  10 variables (0 integer), 4 equations, 4 slacks
Model:        6 variables, 4 constraints (0 equalities), 26 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; quadratic constraints
Reference:    3.13580575006, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       hs097.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=0.31))
    x.append(m.Var(0, lb=0, ub=0.068))
    x.append(m.Var(0, lb=0, ub=0.042))
    x.append(m.Var(0, lb=0, ub=0.028))
    x.append(m.Var(0, lb=0, ub=0.0134))
    x.append(m.Var(0, lb=0, ub=0.046))
    m.Equation(17.1*x[0] + 204.2*x[1] + 212.3*x[2] + 623.4*x[3] + 1495.5*x[4] + 38.2*x[5] - 169*(x[0]*x[1])
        - 3580*(x[1]*x[3]) - 3810*(x[2]*x[3]) - 18500*(x[2]*x[4]) - 24300*(x[3]*x[4]) >= 32.97)
    m.Equation(17.9*x[0] + 113.9*x[1] + 169.7*x[2] + 337.8*x[3] + 1385.2*x[4] + 36.8*x[5] - 139*(x[0]*x[1])
        - 2450*(x[2]*x[3]) - 16600*(x[2]*x[4]) - 17200*(x[3]*x[4]) >= 25.12)
    m.Equation(26000*(x[2]*x[3]) - 70*x[2] - 819*x[3] - 273*x[5] >= -29.08)
    m.Equation(159.9*x[0] + 587*x[2] + 391*x[3] + 2198*x[4] - 311*x[5] - 14000*(x[0]*x[4]) >= -78.02)
    m.Minimize(4.3*x[0] + 63.3*x[1] + 15.8*x[2] + 68.5*x[3] + 4.7*x[4] + 31.8*x[5])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
