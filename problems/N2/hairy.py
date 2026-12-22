"""hairy

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  hairy problem in two variables. The surface defined by this function has a large number of
              relatively sharp hills between which a valley leads to the minimizer
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: trigonometric sqrt
Reference:    19.9999999902, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hairy.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-5))
    x.append(m.Var(-7))
    m.Minimize(30*(m.sin(7*x[0])**2*m.cos(7*x[1])**2) + 100*m.sqrt((x[0] - x[1])**2 + 0.01)
        + 100*m.sqrt(x[0]**2 + 0.01))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
