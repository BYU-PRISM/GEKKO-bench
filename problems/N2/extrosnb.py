"""extrosnb

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  The extended Rosenbrock function (nonseparable version)
Type:         NLP, minimize
Solver size:  10 variables (0 integer), 0 equations, 0 slacks
Model:        10 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained
Reference:    0.0, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       extrosnb.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(10)]
    m.Minimize((x[0] - 1)**2 + 100*(x[1] - x[0]**2)**2 + 100*(x[2] - x[1]**2)**2 + 100*(x[3] - x[2]**2)**2
        + 100*(x[4] - x[3]**2)**2 + 100*(x[5] - x[4]**2)**2 + 100*(x[6] - x[5]**2)**2
        + 100*(x[7] - x[6]**2)**2 + 100*(x[8] - x[7]**2)**2 + 100*(x[9] - x[8]**2)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
