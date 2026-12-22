"""zangwil3

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Zangwill's problem in 3 variables
Type:         LP, minimize
Solver size:  3 variables (0 integer), 3 equations, 0 slacks
Model:        3 variables, 3 constraints (3 equalities), 9 linear or quadratic nonzeros
Features:     equality constraints only; no objective (feasibility)
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       zangwil3.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(100))
    x.append(m.Var(-1))
    x.append(m.Var(2.5))
    m.Equation(x[0] - x[1] + x[2] == 0)
    m.Equation(x[1] - x[0] + x[2] == 0)
    m.Equation(x[0] + x[1] - x[2] == 0)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
