"""hs108

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 108 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  23 variables (0 integer), 14 equations, 14 slacks
Model:        9 variables, 14 constraints (0 equalities), 1 linear or quadratic nonzero
Features:     nonconvex; inequality constraints only; quadratic constraints
Reference:    -0.866025422375, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       hs108.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(9)]
    m.Equation(-x[3]**2 - x[2]**2 >= -1)
    m.Equation(-x[5]**2 - x[4]**2 >= -1)
    m.Equation(-x[8]**2 >= -1)
    m.Equation(-(x[1] - x[8])**2 - x[0]**2 >= -1)
    m.Equation(-(x[1] - x[5])**2 - (x[0] - x[4])**2 >= -1)
    m.Equation(-(x[1] - x[7])**2 - (x[0] - x[6])**2 >= -1)
    m.Equation(-(x[3] - x[7])**2 - (x[2] - x[6])**2 >= -1)
    m.Equation(-(x[3] - x[5])**2 - (x[2] - x[4])**2 >= -1)
    m.Equation(-(x[7] - x[8])**2 - x[6]**2 >= -1)
    m.Equation(x[0]*x[3] - x[1]*x[2] >= 0)
    m.Equation(x[2]*x[8] >= 0)
    m.Equation(-(x[4]*x[8]) >= 0)
    m.Equation(x[4]*x[7] - x[5]*x[6] >= 0)
    m.Equation(x[8] >= 0)
    m.Minimize(0.5*(x[1]*x[2]) - 0.5*(x[0]*x[3]) - 0.5*(x[2]*x[8]) + 0.5*(x[4]*x[8]) - 0.5*(x[4]*x[7])
        + 0.5*(x[5]*x[6]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
