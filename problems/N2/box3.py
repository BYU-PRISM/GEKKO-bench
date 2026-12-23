"""box3

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Box problem in 3 variables
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 0 equations, 0 slacks
Model:        3 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     unbounded; convexity not established; unconstrained; functions: exp
Reference:    unbounded (SCIP on the source file)
Checked:      model equals the source; feasible, no reference
Source:       box3.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0))
    x.append(m.Var(10))
    x.append(m.Var(1))
    m.Minimize((m.exp(-(0.1*x[0])) - m.exp(-(0.1*x[1])) - 0.9048374180359595*x[2] + 0.36787944117144233*x[2])**2
        + (m.exp(-(0.2*x[0])) - m.exp(-(0.2*x[1])) - 0.8187307530779818*x[2] + 0.1353352832366127*x[2])**2
        + (m.exp(-(0.30000000000000004*x[0])) - m.exp(-(0.30000000000000004*x[1])) - 0.7408182206817179*x[2]
        + 0.049787068367863924*x[2])**2
        + (m.exp(-(0.4*x[0])) - m.exp(-(0.4*x[1])) - 0.6703200460356393*x[2] + 0.01831563888873418*x[2])**2
        + (m.exp(-(0.5*x[0])) - m.exp(-(0.5*x[1])) - 0.6065306597126334*x[2] + 0.006737946999085467*x[2])**2
        + (m.exp(-(0.6000000000000001*x[0])) - m.exp(-(0.6000000000000001*x[1])) - 0.5488116360940264*x[2]
        + 0.0024787521766663563*x[2])**2
        + (m.exp(-(0.7000000000000001*x[0])) - m.exp(-(0.7000000000000001*x[1])) - 0.49658530379140947*x[2]
        + 0.0009118819655545154*x[2])**2
        + (m.exp(-(0.8*x[0])) - m.exp(-(0.8*x[1])) - 0.44932896411722156*x[2] + 0.00033546262790251185*x[2])**2
        + (m.exp(-(0.9*x[0])) - m.exp(-(0.9*x[1])) - 0.4065696597405991*x[2] + 0.00012340980408667956*x[2])**2
        + (m.exp(-x[0]) - m.exp(-x[1]) - 0.36787944117144233*x[2] + 4.5399929762484854e-05*x[2])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
