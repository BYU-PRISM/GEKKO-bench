"""hs100lnp

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 100 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  7 variables (0 integer), 2 equations, 0 slacks
Model:        7 variables, 2 constraints (2 equalities), 6 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; quadratic constraints; nonlinear
              constraints
Reference:    680.630056474, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs100lnp.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1))
    x.append(m.Var(2))
    x.append(m.Var(0))
    x.append(m.Var(4))
    x.append(m.Var(0))
    x += [m.Var(1) for _ in range(2)]
    m.Equation(x[2] + 5*x[4] + 2*x[0]**2 + 3*x[1]**4 + 4*x[3]**2 == 127)
    m.Equation(11*x[6] - 5*x[5] - 4*x[0]**2 - x[1]**2 + 3*(x[0]*x[1]) - 2*x[2]**2 == 0)
    m.Minimize((x[0] - 10)**2 - 10*x[5] - 8*x[6] + 5*(x[1] - 12)**2 + x[2]**4 + 3*(x[3] - 11)**2 + 10*x[4]**6
        + 7*x[5]**2 + x[6]**4 - 4*(x[5]*x[6]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
