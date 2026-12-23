"""maratos

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  The Maratos problem with penalty parameter = 0.000001
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 1 equation, 0 slacks
Model:        2 variables, 1 constraint (1 equalities), 1 linear or quadratic nonzero
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    -1.00000001002, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       maratos.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1.1))
    x.append(m.Var(0.1))
    m.Equation(x[0]**2 + x[1]**2 == 1)
    m.Minimize(1e-06*x[0]**2 - x[0] + 1e-06*x[1]**2 - 1e-06)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
