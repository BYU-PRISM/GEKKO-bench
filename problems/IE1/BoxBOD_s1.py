"""BoxBOD_s1

Set:          IE1, NIST nonlinear regression (StRD)
Application:  nonlinear regression to measured data, NIST data set BoxBOD, start 1
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: exp
Reference:    1168.0088766, optimal (NIST StRD certified residual sum of squares)
Checked:      model equals the source; feasible, worse than the reference
Source:       BoxBOD_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(2)]
    m.Minimize((109 - x[0]*(1 - m.exp(-x[1])))**2 + (149 - x[0]*(1 - m.exp(-(2*x[1]))))**2
        + (149 - x[0]*(1 - m.exp(-(3*x[1]))))**2 + (191 - x[0]*(1 - m.exp(-(5*x[1]))))**2
        + (213 - x[0]*(1 - m.exp(-(7*x[1]))))**2 + (224 - x[0]*(1 - m.exp(-(10*x[1]))))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
