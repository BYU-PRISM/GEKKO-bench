"""beale

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Beale problem in 2 variables
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained
Reference:    4.34256970662e-18, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       beale.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(2)]
    m.Minimize((x[0]*(1 - x[1]) - 1.5)**2 + (x[0]*(1 - x[1]**2) - 2.25)**2 + (x[0]*(1 - x[1]**3) - 2.625)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
