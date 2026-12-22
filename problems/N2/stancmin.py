"""stancmin

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  simple fractional programming problem
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 2 equations, 2 slacks
Model:        3 variables, 2 constraints (0 equalities), 6 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; functions: division
Reference:    4.24999994629, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       stancmin.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(50, lb=0) for _ in range(3)]
    m.Equation(3*x[0] + 4*x[1] + x[2] <= 2)
    m.Equation(x[0] + 4*x[1] + x[2] <= 1)
    m.Minimize(-((6*x[1] + 3*x[0] + 2*x[2] - 11)/(x[0] + 4*x[1] + x[2] + 1)))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
