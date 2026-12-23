"""rosenmmx

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear minmax problem in four variables by Rosen
Type:         NLP, minimize
Solver size:  9 variables (0 integer), 4 equations, 4 slacks
Model:        5 variables, 4 constraints (0 equalities), 21 linear or quadratic nonzeros
Features:     convex; inequality constraints only; quadratic constraints
Reference:    -44.000000187, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       rosenmmx.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(5)]
    m.Equation(7*x[3] - 5*x[0] - 5*x[1] - 21*x[2] - x[4] + x[0]**2 + x[1]**2 + 2*x[2]**2 + x[3]**2 <= 0)
    m.Equation(5*x[0] - 15*x[1] - 11*x[2] - 3*x[3] - x[4] + 11*x[0]**2 + 11*x[1]**2 + 11*x[2]**2 + 11*x[3]**2
        + x[2]**2 <= 80)
    m.Equation(11*x[0]**2 - 15*x[0] - 5*x[1] - 21*x[2] - 3*x[3] - x[4] + 21*x[1]**2 + 12*x[2]**2 + 21*x[3]**2 <= 100)
    m.Equation(15*x[0] - 15*x[1] - 21*x[2] - 3*x[3] - x[4] + 11*x[0]**2 + 11*x[1]**2 + 12*x[2]**2 + x[3]**2 <= 50)
    m.Minimize(x[4])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
