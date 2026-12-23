"""allinitu

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  problem with "all in it". Intended to verify that changes to LANCELOT are safe
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 2 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: trigonometric
Reference:    5.74438491032, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       allinitu.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(4)]
    m.Minimize(x[2] + x[3] + x[0]**2 + x[1]**2 + (x[2] + x[3])**2 + m.sin(x[2])**2 + x[0]**2*x[1]**2 + m.sin(x[2])**2
        + (x[3] - 1)**2 + (x[1]**2)**2 + (x[2]**2 + (x[3] + x[0])**2)**2
        + (x[0] + m.sin(x[3])**2 + x[1]**2*x[2]**2 - 4)**2 + m.sin(x[3])**4 - 4)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
