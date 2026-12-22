"""extrasim

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  extremely simple linear program
Type:         LP, minimize
Solver size:  2 variables (0 integer), 1 equation, 0 slacks
Model:        2 variables, 1 constraint (1 equalities), 3 linear or quadratic nonzeros
Features:     equality constraints only
Reference:    1.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       extrasim.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0))
    m.Equation(x[0] + 2*x[1] == 2)
    m.Minimize(x[0] + 1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
