"""aljazzaf

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 1 equation, 0 slacks
Model:        3 variables, 1 constraint (1 equalities), 1 linear or quadratic nonzero
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    75.0049990489, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       aljazzaf.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(3)]
    m.Equation(5000.5*x[0]**2 - x[2] + 10000*(x[1] - 1)**2 == -1)
    m.Minimize(100*(x[2] - 0.5)**2 + 50.005*(x[0] + 1)**2 + 0.010000000000005116*(x[1] - 1)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
