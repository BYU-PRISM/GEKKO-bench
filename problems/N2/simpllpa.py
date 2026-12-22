"""simpllpa

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  simple linear programming problem in 2 variables
Type:         LP, minimize
Solver size:  4 variables (0 integer), 2 equations, 2 slacks
Model:        2 variables, 2 constraints (0 equalities), 6 linear or quadratic nonzeros
Features:     inequality constraints only
Reference:    1.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       simpllpa.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(2)]
    m.Equation(x[0] + x[1] >= 1)
    m.Equation(x[0] + 2*x[1] >= 1.5)
    m.Minimize(2*x[0] + x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
