"""trig

Set:          X2, MINLPLib
Application:  Test Problem
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 1 equation, 1 slack
Model:        1 variable, 1 constraint (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions:
              trigonometric
Reference:    -3.762500358, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       trig.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1, lb=-2, ub=5))
    m.Equation(5*m.sin(x[0]) - x[0] <= 0)
    m.Minimize(m.sin(11*x[0]) + m.cos(13*x[0]) - m.sin(17*x[0]) - m.cos(19*x[0]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
