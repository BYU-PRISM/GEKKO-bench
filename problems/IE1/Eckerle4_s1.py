"""Eckerle4_s1

Set:          IE1, NIST nonlinear regression (StRD)
Application:  nonlinear regression to measured data, NIST data set Eckerle4, start 1
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 0 equations, 0 slacks
Model:        3 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: exp division
Reference:    0.0014635887487, optimal (NIST StRD certified residual sum of squares)
Checked:      model equals the source; feasible, worse than the reference
Source:       Eckerle4_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1))
    x.append(m.Var(10))
    x.append(m.Var(500))
    m.Minimize((0.0001575 - x[0]/x[1]*m.exp(-(0.5*((400 - x[2])/x[1])**2)))**2
        + (0.0001699 - x[0]/x[1]*m.exp(-(0.5*((405 - x[2])/x[1])**2)))**2
        + (0.000235 - x[0]/x[1]*m.exp(-(0.5*((410 - x[2])/x[1])**2)))**2
        + (0.0003102 - x[0]/x[1]*m.exp(-(0.5*((415 - x[2])/x[1])**2)))**2
        + (0.0004917 - x[0]/x[1]*m.exp(-(0.5*((420 - x[2])/x[1])**2)))**2
        + (0.000871 - x[0]/x[1]*m.exp(-(0.5*((425 - x[2])/x[1])**2)))**2
        + (0.0017418 - x[0]/x[1]*m.exp(-(0.5*((430 - x[2])/x[1])**2)))**2
        + (0.00464 - x[0]/x[1]*m.exp(-(0.5*((435 - x[2])/x[1])**2)))**2
        + (0.0065895 - x[0]/x[1]*m.exp(-(0.5*((436.5 - x[2])/x[1])**2)))**2
        + (0.0097302 - x[0]/x[1]*m.exp(-(0.5*((438 - x[2])/x[1])**2)))**2
        + (0.0149002 - x[0]/x[1]*m.exp(-(0.5*((439.5 - x[2])/x[1])**2)))**2
        + (0.023731 - x[0]/x[1]*m.exp(-(0.5*((441 - x[2])/x[1])**2)))**2
        + (0.0401683 - x[0]/x[1]*m.exp(-(0.5*((442.5 - x[2])/x[1])**2)))**2
        + (0.0712559 - x[0]/x[1]*m.exp(-(0.5*((444 - x[2])/x[1])**2)))**2
        + (0.1264458 - x[0]/x[1]*m.exp(-(0.5*((445.5 - x[2])/x[1])**2)))**2
        + (0.2073413 - x[0]/x[1]*m.exp(-(0.5*((447 - x[2])/x[1])**2)))**2
        + (0.2902366 - x[0]/x[1]*m.exp(-(0.5*((448.5 - x[2])/x[1])**2)))**2
        + (0.3445623 - x[0]/x[1]*m.exp(-(0.5*((450 - x[2])/x[1])**2)))**2
        + (0.3698049 - x[0]/x[1]*m.exp(-(0.5*((451.5 - x[2])/x[1])**2)))**2
        + (0.3668534 - x[0]/x[1]*m.exp(-(0.5*((453 - x[2])/x[1])**2)))**2
        + (0.3106727 - x[0]/x[1]*m.exp(-(0.5*((454.5 - x[2])/x[1])**2)))**2
        + (0.2078154 - x[0]/x[1]*m.exp(-(0.5*((456 - x[2])/x[1])**2)))**2
        + (0.1164354 - x[0]/x[1]*m.exp(-(0.5*((457.5 - x[2])/x[1])**2)))**2
        + (0.0616764 - x[0]/x[1]*m.exp(-(0.5*((459 - x[2])/x[1])**2)))**2
        + (0.03372 - x[0]/x[1]*m.exp(-(0.5*((460.5 - x[2])/x[1])**2)))**2
        + (0.0194023 - x[0]/x[1]*m.exp(-(0.5*((462 - x[2])/x[1])**2)))**2
        + (0.0117831 - x[0]/x[1]*m.exp(-(0.5*((463.5 - x[2])/x[1])**2)))**2
        + (0.0074357 - x[0]/x[1]*m.exp(-(0.5*((465 - x[2])/x[1])**2)))**2
        + (0.0022732 - x[0]/x[1]*m.exp(-(0.5*((470 - x[2])/x[1])**2)))**2
        + (0.00088 - x[0]/x[1]*m.exp(-(0.5*((475 - x[2])/x[1])**2)))**2
        + (0.0004579 - x[0]/x[1]*m.exp(-(0.5*((480 - x[2])/x[1])**2)))**2
        + (0.0002345 - x[0]/x[1]*m.exp(-(0.5*((485 - x[2])/x[1])**2)))**2
        + (0.0001586 - x[0]/x[1]*m.exp(-(0.5*((490 - x[2])/x[1])**2)))**2
        + (0.0001143 - x[0]/x[1]*m.exp(-(0.5*((495 - x[2])/x[1])**2)))**2
        + (7.1e-05 - x[0]/x[1]*m.exp(-(0.5*((500 - x[2])/x[1])**2)))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
