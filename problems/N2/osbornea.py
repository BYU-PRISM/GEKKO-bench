"""osbornea

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Osborne first problem in 5 variables. This function is a nonlinear least squares with 33 groups.
              Each group has 2 nonlinear elements and one linear element
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 0 equations, 0 slacks
Model:        5 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: exp
Reference:    5.4648946975e-05, optimal (NIST StRD certified residual sum of squares)
Checked:      model equals the source; same answer
Source:       osbornea.nl
Also in:      IE1/MGH17_s2
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.5))
    x.append(m.Var(1.5))
    x.append(m.Var(-1))
    x.append(m.Var(0.01))
    x.append(m.Var(0.02))
    m.Minimize((0.844 - x[0] - x[1] - x[2])**2 + (0.908 - x[0] - x[1]*m.exp(-(10*x[3])) - x[2]*m.exp(-(10*x[4])))**2
        + (0.932 - x[0] - x[1]*m.exp(-(20*x[3])) - x[2]*m.exp(-(20*x[4])))**2
        + (0.936 - x[0] - x[1]*m.exp(-(30*x[3])) - x[2]*m.exp(-(30*x[4])))**2
        + (0.925 - x[0] - x[1]*m.exp(-(40*x[3])) - x[2]*m.exp(-(40*x[4])))**2
        + (0.908 - x[0] - x[1]*m.exp(-(50*x[3])) - x[2]*m.exp(-(50*x[4])))**2
        + (0.881 - x[0] - x[1]*m.exp(-(60*x[3])) - x[2]*m.exp(-(60*x[4])))**2
        + (0.85 - x[0] - x[1]*m.exp(-(70*x[3])) - x[2]*m.exp(-(70*x[4])))**2
        + (0.818 - x[0] - x[1]*m.exp(-(80*x[3])) - x[2]*m.exp(-(80*x[4])))**2
        + (0.784 - x[0] - x[1]*m.exp(-(90*x[3])) - x[2]*m.exp(-(90*x[4])))**2
        + (0.751 - x[0] - x[1]*m.exp(-(100*x[3])) - x[2]*m.exp(-(100*x[4])))**2
        + (0.718 - x[0] - x[1]*m.exp(-(110*x[3])) - x[2]*m.exp(-(110*x[4])))**2
        + (0.685 - x[0] - x[1]*m.exp(-(120*x[3])) - x[2]*m.exp(-(120*x[4])))**2
        + (0.658 - x[0] - x[1]*m.exp(-(130*x[3])) - x[2]*m.exp(-(130*x[4])))**2
        + (0.628 - x[0] - x[1]*m.exp(-(140*x[3])) - x[2]*m.exp(-(140*x[4])))**2
        + (0.603 - x[0] - x[1]*m.exp(-(150*x[3])) - x[2]*m.exp(-(150*x[4])))**2
        + (0.58 - x[0] - x[1]*m.exp(-(160*x[3])) - x[2]*m.exp(-(160*x[4])))**2
        + (0.558 - x[0] - x[1]*m.exp(-(170*x[3])) - x[2]*m.exp(-(170*x[4])))**2
        + (0.538 - x[0] - x[1]*m.exp(-(180*x[3])) - x[2]*m.exp(-(180*x[4])))**2
        + (0.522 - x[0] - x[1]*m.exp(-(190*x[3])) - x[2]*m.exp(-(190*x[4])))**2
        + (0.506 - x[0] - x[1]*m.exp(-(200*x[3])) - x[2]*m.exp(-(200*x[4])))**2
        + (0.49 - x[0] - x[1]*m.exp(-(210*x[3])) - x[2]*m.exp(-(210*x[4])))**2
        + (0.478 - x[0] - x[1]*m.exp(-(220*x[3])) - x[2]*m.exp(-(220*x[4])))**2
        + (0.467 - x[0] - x[1]*m.exp(-(230*x[3])) - x[2]*m.exp(-(230*x[4])))**2
        + (0.457 - x[0] - x[1]*m.exp(-(240*x[3])) - x[2]*m.exp(-(240*x[4])))**2
        + (0.448 - x[0] - x[1]*m.exp(-(250*x[3])) - x[2]*m.exp(-(250*x[4])))**2
        + (0.438 - x[0] - x[1]*m.exp(-(260*x[3])) - x[2]*m.exp(-(260*x[4])))**2
        + (0.431 - x[0] - x[1]*m.exp(-(270*x[3])) - x[2]*m.exp(-(270*x[4])))**2
        + (0.424 - x[0] - x[1]*m.exp(-(280*x[3])) - x[2]*m.exp(-(280*x[4])))**2
        + (0.42 - x[0] - x[1]*m.exp(-(290*x[3])) - x[2]*m.exp(-(290*x[4])))**2
        + (0.414 - x[0] - x[1]*m.exp(-(300*x[3])) - x[2]*m.exp(-(300*x[4])))**2
        + (0.411 - x[0] - x[1]*m.exp(-(310*x[3])) - x[2]*m.exp(-(310*x[4])))**2
        + (0.406 - x[0] - x[1]*m.exp(-(320*x[3])) - x[2]*m.exp(-(320*x[4])))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
