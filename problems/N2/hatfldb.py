"""hatfldb

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  test problem from the OPTIMA user manual
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 1 equation, 1 slack
Model:        4 variables, 1 constraint (0 equalities), 1 linear or quadratic nonzero
Features:     convexity not established; inequality constraints only; functions: sqrt
Reference:    0.00557279742552, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hatfldb.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.1, lb=1e-07) for _ in range(4)]
    m.Equation(x[1] <= 0.8)
    m.Minimize((x[0] - 1)**2 + (x[0] - m.sqrt(x[1]))**2 + (x[1] - m.sqrt(x[2]))**2 + (x[2] - m.sqrt(x[3]))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
