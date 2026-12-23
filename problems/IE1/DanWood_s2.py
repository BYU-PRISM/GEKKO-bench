"""DanWood_s2

Set:          IE1, NIST nonlinear regression (StRD)
Application:  nonlinear regression to measured data, NIST data set DanWood, start 2
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: powers
Reference:    0.0043173084083, optimal (NIST StRD certified residual sum of squares)
Checked:      model equals the source; same answer
Source:       DanWood_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.7))
    x.append(m.Var(4))
    m.Minimize((2.138 - x[0]*1.309**x[1])**2 + (3.421 - x[0]*1.471**x[1])**2 + (3.597 - x[0]*1.49**x[1])**2
        + (4.34 - x[0]*1.565**x[1])**2 + (4.882 - x[0]*1.611**x[1])**2 + (5.66 - x[0]*1.68**x[1])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
