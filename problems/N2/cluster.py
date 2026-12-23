"""cluster

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 2 equations, 0 slacks
Model:        2 variables, 2 constraints (2 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; no objective (feasibility); nonlinear
              constraints; functions: trigonometric
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       cluster.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(2)]
    m.Equation((x[0] - x[1]*x[1])*(x[0] - m.sin(x[1])) == 0)
    m.Equation((m.cos(x[1]) - x[0])*(x[1] - m.cos(x[0])) == 0)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
