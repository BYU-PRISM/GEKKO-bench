"""bt2

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 1 equation, 0 slacks
Model:        3 variables, 1 constraint (1 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; nonlinear constraints
Reference:    0.0325679368932, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       bt2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(10) for _ in range(3)]
    m.Equation(x[0]*(x[1]**2 + 1) + x[2]**4 == 8.2426407)
    m.Minimize((x[0] - 1)**2 + (x[0] - x[1])**2 + (x[1] - x[2])**4)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
