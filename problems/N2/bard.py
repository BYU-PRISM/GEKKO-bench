"""bard

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Bard problem in 3 variables. This function is a nonlinear least squares with 15 groups. Each
              group has a linear and a nonlinear element
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 0 equations, 0 slacks
Model:        3 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: division
Reference:    0.00821487730658, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       bard.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(3)]
    m.Minimize((0.14 - x[0] - 1/(15*x[1] + x[2]))**2 + (0.18 - x[0] - 2/(14*x[1] + 2*x[2]))**2
        + (0.22 - x[0] - 3/(13*x[1] + 3*x[2]))**2 + (0.25 - x[0] - 4/(12*x[1] + 4*x[2]))**2
        + (0.29 - x[0] - 5/(11*x[1] + 5*x[2]))**2 + (0.32 - x[0] - 6/(10*x[1] + 6*x[2]))**2
        + (0.35 - x[0] - 7/(9*x[1] + 7*x[2]))**2 + (0.39 - x[0] - 8/(8*x[1] + 8*x[2]))**2
        + (0.37 - x[0] - 9/(7*x[1] + 7*x[2]))**2 + (0.58 - x[0] - 10/(6*x[1] + 6*x[2]))**2
        + (0.73 - x[0] - 11/(5*x[1] + 5*x[2]))**2 + (0.96 - x[0] - 12/(4*x[1] + 4*x[2]))**2
        + (1.34 - x[0] - 13/(3*x[1] + 3*x[2]))**2 + (2.1 - x[0] - 14/(2*x[1] + 2*x[2]))**2
        + (4.39 - x[0] - 15/(x[1] + x[2]))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
