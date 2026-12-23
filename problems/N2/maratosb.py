"""maratosb

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  variant of the Maratos problem with penalty parameter = 0.000001
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 1 linear or quadratic nonzero
Features:     convexity not established; unconstrained
Reference:    -1.00000101057, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       maratosb.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(2)]
    m.Minimize(x[0] + 1000000*(x[0]**2 + x[1]**2 - 1)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
