"""Lanczos1_s1

Set:          IE1, NIST nonlinear regression (StRD)
Application:  nonlinear regression to measured data, NIST data set Lanczos1, start 1
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 0 equations, 0 slacks
Model:        6 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: exp
Reference:    1.4307867721e-25, optimal (NIST StRD certified residual sum of squares)
Checked:      model equals the source; same answer
Source:       Lanczos1_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1.2))
    x.append(m.Var(0.3))
    x.append(m.Var(5.6))
    x.append(m.Var(5.5))
    x.append(m.Var(6.5))
    x.append(m.Var(7.6))
    m.Minimize((2.5134 - x[0] - x[2] - x[4])**2
        + (2.044333373291 - x[0]*m.exp(-(0.05*x[1])) - x[2]*m.exp(-(0.05*x[3])) - x[4]*m.exp(-(0.05*x[5])))**2
        + (1.668404436564 - x[0]*m.exp(-(0.1*x[1])) - x[2]*m.exp(-(0.1*x[3])) - x[4]*m.exp(-(0.1*x[5])))**2
        + (1.366418021208 - x[0]*m.exp(-(0.15*x[1])) - x[2]*m.exp(-(0.15*x[3])) - x[4]*m.exp(-(0.15*x[5])))**2
        + (1.123232487372 - x[0]*m.exp(-(0.2*x[1])) - x[2]*m.exp(-(0.2*x[3])) - x[4]*m.exp(-(0.2*x[5])))**2
        + (0.9268897180037 - x[0]*m.exp(-(0.25*x[1])) - x[2]*m.exp(-(0.25*x[3])) - x[4]*m.exp(-(0.25*x[5])))**2
        + (0.7679338563728 - x[0]*m.exp(-(0.3*x[1])) - x[2]*m.exp(-(0.3*x[3])) - x[4]*m.exp(-(0.3*x[5])))**2
        + (0.6388775523106 - x[0]*m.exp(-(0.35*x[1])) - x[2]*m.exp(-(0.35*x[3])) - x[4]*m.exp(-(0.35*x[5])))**2
        + (0.5337835317402 - x[0]*m.exp(-(0.4*x[1])) - x[2]*m.exp(-(0.4*x[3])) - x[4]*m.exp(-(0.4*x[5])))**2
        + (0.4479363617347 - x[0]*m.exp(-(0.45*x[1])) - x[2]*m.exp(-(0.45*x[3])) - x[4]*m.exp(-(0.45*x[5])))**2
        + (0.377584788435 - x[0]*m.exp(-(0.5*x[1])) - x[2]*m.exp(-(0.5*x[3])) - x[4]*m.exp(-(0.5*x[5])))**2
        + (0.3197393199326 - x[0]*m.exp(-(0.55*x[1])) - x[2]*m.exp(-(0.55*x[3])) - x[4]*m.exp(-(0.55*x[5])))**2
        + (0.2720130773746 - x[0]*m.exp(-(0.6*x[1])) - x[2]*m.exp(-(0.6*x[3])) - x[4]*m.exp(-(0.6*x[5])))**2
        + (0.2324965529032 - x[0]*m.exp(-(0.65*x[1])) - x[2]*m.exp(-(0.65*x[3])) - x[4]*m.exp(-(0.65*x[5])))**2
        + (0.1996589546065 - x[0]*m.exp(-(0.7*x[1])) - x[2]*m.exp(-(0.7*x[3])) - x[4]*m.exp(-(0.7*x[5])))**2
        + (0.1722704126914 - x[0]*m.exp(-(0.75*x[1])) - x[2]*m.exp(-(0.75*x[3])) - x[4]*m.exp(-(0.75*x[5])))**2
        + (0.1493405660168 - x[0]*m.exp(-(0.8*x[1])) - x[2]*m.exp(-(0.8*x[3])) - x[4]*m.exp(-(0.8*x[5])))**2
        + (0.1300700206922 - x[0]*m.exp(-(0.85*x[1])) - x[2]*m.exp(-(0.85*x[3])) - x[4]*m.exp(-(0.85*x[5])))**2
        + (0.1138119324644 - x[0]*m.exp(-(0.9*x[1])) - x[2]*m.exp(-(0.9*x[3])) - x[4]*m.exp(-(0.9*x[5])))**2
        + (0.1000415587559 - x[0]*m.exp(-(0.95*x[1])) - x[2]*m.exp(-(0.95*x[3])) - x[4]*m.exp(-(0.95*x[5])))**2
        + (0.0883320908454 - x[0]*m.exp(-x[1]) - x[2]*m.exp(-x[3]) - x[4]*m.exp(-x[5]))**2
        + (0.0783354401935 - x[0]*m.exp(-(1.05*x[1])) - x[2]*m.exp(-(1.05*x[3])) - x[4]*m.exp(-(1.05*x[5])))**2
        + (0.06976693743449 - x[0]*m.exp(-(1.1*x[1])) - x[2]*m.exp(-(1.1*x[3])) - x[4]*m.exp(-(1.1*x[5])))**2
        + (0.06239312536719 - x[0]*m.exp(-(1.15*x[1])) - x[2]*m.exp(-(1.15*x[3])) - x[4]*m.exp(-(1.15*x[5])))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
