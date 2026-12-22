"""himmelba

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  two variables problems by Himmelblau
Type:         LP, minimize
Solver size:  2 variables (0 integer), 2 equations, 0 slacks
Model:        2 variables, 2 constraints (2 equalities), 2 linear or quadratic nonzeros
Features:     equality constraints only; no objective (feasibility)
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       himmelba.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(8))
    x.append(m.Var(9))
    m.Equation(4*x[0] == 20)
    m.Equation(x[1] == 6)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
