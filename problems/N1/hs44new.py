"""hs44new

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 44 in Hock-Schittkowski
Type:         QP, minimize
Solver size:  10 variables (0 integer), 6 equations, 6 slacks
Model:        4 variables, 6 constraints (0 equalities), 15 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -15.0000003424, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs44new.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1, lb=0) for _ in range(4)]
    m.Equation(-x[0] - x[1] >= -8)
    m.Equation(-(4*x[0]) - x[1] >= -12)
    m.Equation(-(3*x[0]) - 4*x[1] >= -12)
    m.Equation(-(2*x[2]) - x[3] >= -8)
    m.Equation(-x[2] - 2*x[3] >= -8)
    m.Equation(-x[2] - x[3] >= -5)
    m.Minimize(x[0] - x[1] - x[2] - x[0]*x[2] + x[0]*x[3] + x[1]*x[2] - x[1]*x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
