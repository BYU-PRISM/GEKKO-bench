"""kowosb

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  problem arising in the analysis of kinetic data for an enzyme reaction, known under the name of
              Kowalik and Osborne problem in 4 variables
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: division
Reference:    0.00030750560385, optimal (NIST StRD certified residual sum of squares)
Checked:      model equals the source; same answer
Source:       kowosb.nl
Also in:      IE1/MGH09_s2
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.25))
    x.append(m.Var(0.39))
    x.append(m.Var(0.415))
    x.append(m.Var(0.39))
    m.Minimize((0.1957 - x[0]*(4*x[1] + 16)/(4*x[2] + x[3] + 16))**2
        + (0.1947 - x[0]*(2*x[1] + 4)/(2*x[2] + x[3] + 4))**2
        + (0.1735 - x[0]*(x[1] + 1)/(x[2] + x[3] + 1))**2
        + (0.16 - x[0]*(0.5*x[1] + 0.25)/(0.5*x[2] + x[3] + 0.25))**2
        + (0.0844 - x[0]*(0.25*x[1] + 0.0625)/(0.25*x[2] + x[3] + 0.0625))**2
        + (0.0627 - x[0]*(0.167*x[1] + 0.027889000000000004)/(0.167*x[2] + x[3] + 0.027889000000000004))**2
        + (0.0456 - x[0]*(0.125*x[1] + 0.015625)/(0.125*x[2] + x[3] + 0.015625))**2
        + (0.0342 - x[0]*(0.1*x[1] + 0.010000000000000002)/(0.1*x[2] + x[3] + 0.010000000000000002))**2
        + (0.0323 - x[0]*(0.0833*x[1] + 0.00693889)/(0.0833*x[2] + x[3] + 0.00693889))**2
        + (0.0235 - x[0]*(0.0714*x[1] + 0.00509796)/(0.0714*x[2] + x[3] + 0.00509796))**2
        + (0.0246 - x[0]*(0.0625*x[1] + 0.00390625)/(0.0625*x[2] + x[3] + 0.00390625))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
