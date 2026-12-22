"""Chwirut2_s2

Set:          IE1, NIST nonlinear regression (StRD)
Application:  nonlinear regression to measured data, NIST data set Chwirut2, start 2
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 0 equations, 0 slacks
Model:        3 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: exp division
Reference:    513.04802941, optimal (NIST StRD certified residual sum of squares)
Checked:      model equals the source; same answer
Source:       Chwirut2_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.15))
    x.append(m.Var(0.008))
    x.append(m.Var(0.01))
    m.Minimize((92.9 - m.exp(-(0.5*x[0]))/(x[1] + 0.5*x[2]))**2 + (57.1 - m.exp(-x[0])/(x[1] + x[2]))**2
        + (31.05 - m.exp(-(1.75*x[0]))/(x[1] + 1.75*x[2]))**2
        + (11.5875 - m.exp(-(3.75*x[0]))/(x[1] + 3.75*x[2]))**2
        + (8.025 - m.exp(-(5.75*x[0]))/(x[1] + 5.75*x[2]))**2
        + (63.6 - m.exp(-(0.875*x[0]))/(x[1] + 0.875*x[2]))**2
        + (21.4 - m.exp(-(2.25*x[0]))/(x[1] + 2.25*x[2]))**2
        + (14.25 - m.exp(-(3.25*x[0]))/(x[1] + 3.25*x[2]))**2
        + (8.475 - m.exp(-(5.25*x[0]))/(x[1] + 5.25*x[2]))**2
        + (63.8 - m.exp(-(0.75*x[0]))/(x[1] + 0.75*x[2]))**2
        + (26.8 - m.exp(-(1.75*x[0]))/(x[1] + 1.75*x[2]))**2
        + (16.4625 - m.exp(-(2.75*x[0]))/(x[1] + 2.75*x[2]))**2
        + (7.125 - m.exp(-(4.75*x[0]))/(x[1] + 4.75*x[2]))**2
        + (67.3 - m.exp(-(0.625*x[0]))/(x[1] + 0.625*x[2]))**2
        + (41 - m.exp(-(1.25*x[0]))/(x[1] + 1.25*x[2]))**2
        + (21.15 - m.exp(-(2.25*x[0]))/(x[1] + 2.25*x[2]))**2
        + (8.175 - m.exp(-(4.25*x[0]))/(x[1] + 4.25*x[2]))**2
        + (81.5 - m.exp(-(0.5*x[0]))/(x[1] + 0.5*x[2]))**2 + (13.12 - m.exp(-(3*x[0]))/(x[1] + 3*x[2]))**2
        + (59.9 - m.exp(-(0.75*x[0]))/(x[1] + 0.75*x[2]))**2
        + (14.62 - m.exp(-(3*x[0]))/(x[1] + 3*x[2]))**2 + (32.9 - m.exp(-(1.5*x[0]))/(x[1] + 1.5*x[2]))**2
        + (5.44 - m.exp(-(6*x[0]))/(x[1] + 6*x[2]))**2 + (12.56 - m.exp(-(3*x[0]))/(x[1] + 3*x[2]))**2
        + (5.44 - m.exp(-(6*x[0]))/(x[1] + 6*x[2]))**2 + (32 - m.exp(-(1.5*x[0]))/(x[1] + 1.5*x[2]))**2
        + (13.95 - m.exp(-(3*x[0]))/(x[1] + 3*x[2]))**2 + (75.8 - m.exp(-(0.5*x[0]))/(x[1] + 0.5*x[2]))**2
        + (20 - m.exp(-(2*x[0]))/(x[1] + 2*x[2]))**2 + (10.42 - m.exp(-(4*x[0]))/(x[1] + 4*x[2]))**2
        + (59.5 - m.exp(-(0.75*x[0]))/(x[1] + 0.75*x[2]))**2
        + (21.67 - m.exp(-(2*x[0]))/(x[1] + 2*x[2]))**2 + (8.55 - m.exp(-(5*x[0]))/(x[1] + 5*x[2]))**2
        + (62 - m.exp(-(0.75*x[0]))/(x[1] + 0.75*x[2]))**2
        + (20.2 - m.exp(-(2.25*x[0]))/(x[1] + 2.25*x[2]))**2
        + (7.76 - m.exp(-(3.75*x[0]))/(x[1] + 3.75*x[2]))**2
        + (3.75 - m.exp(-(5.75*x[0]))/(x[1] + 5.75*x[2]))**2
        + (11.81 - m.exp(-(3*x[0]))/(x[1] + 3*x[2]))**2
        + (54.7 - m.exp(-(0.75*x[0]))/(x[1] + 0.75*x[2]))**2
        + (23.7 - m.exp(-(2.5*x[0]))/(x[1] + 2.5*x[2]))**2 + (11.55 - m.exp(-(4*x[0]))/(x[1] + 4*x[2]))**2
        + (61.3 - m.exp(-(0.75*x[0]))/(x[1] + 0.75*x[2]))**2
        + (17.7 - m.exp(-(2.5*x[0]))/(x[1] + 2.5*x[2]))**2 + (8.74 - m.exp(-(4*x[0]))/(x[1] + 4*x[2]))**2
        + (59.2 - m.exp(-(0.75*x[0]))/(x[1] + 0.75*x[2]))**2
        + (16.3 - m.exp(-(2.5*x[0]))/(x[1] + 2.5*x[2]))**2 + (8.62 - m.exp(-(4*x[0]))/(x[1] + 4*x[2]))**2
        + (81 - m.exp(-(0.5*x[0]))/(x[1] + 0.5*x[2]))**2 + (4.87 - m.exp(-(6*x[0]))/(x[1] + 6*x[2]))**2
        + (14.62 - m.exp(-(3*x[0]))/(x[1] + 3*x[2]))**2 + (81.7 - m.exp(-(0.5*x[0]))/(x[1] + 0.5*x[2]))**2
        + (17.17 - m.exp(-(2.75*x[0]))/(x[1] + 2.75*x[2]))**2
        + (81.3 - m.exp(-(0.5*x[0]))/(x[1] + 0.5*x[2]))**2
        + (28.9 - m.exp(-(1.75*x[0]))/(x[1] + 1.75*x[2]))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
