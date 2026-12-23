"""meyer3

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  problem arising in the analysis of the resistance of a thermistor, as formulated by Meyer. This
              function is a nonlinear least squares with 16 groups
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 0 equations, 0 slacks
Model:        3 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: exp division
Reference:    87.9458551707, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       meyer3.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.02))
    x.append(m.Var(4000))
    x.append(m.Var(250))
    m.Minimize((x[0]*m.exp(x[1]/(x[2] + 50)) - 34780)**2 + (x[0]*m.exp(x[1]/(x[2] + 55)) - 28610)**2
        + (x[0]*m.exp(x[1]/(x[2] + 60)) - 23650)**2 + (x[0]*m.exp(x[1]/(x[2] + 65)) - 19630)**2
        + (x[0]*m.exp(x[1]/(x[2] + 70)) - 16370)**2 + (x[0]*m.exp(x[1]/(x[2] + 75)) - 13720)**2
        + (x[0]*m.exp(x[1]/(x[2] + 80)) - 11540)**2 + (x[0]*m.exp(x[1]/(x[2] + 85)) - 9744)**2
        + (x[0]*m.exp(x[1]/(x[2] + 90)) - 8261)**2 + (x[0]*m.exp(x[1]/(x[2] + 95)) - 7030)**2
        + (x[0]*m.exp(x[1]/(x[2] + 100)) - 6005)**2 + (x[0]*m.exp(x[1]/(x[2] + 105)) - 5147)**2
        + (x[0]*m.exp(x[1]/(x[2] + 110)) - 4427)**2 + (x[0]*m.exp(x[1]/(x[2] + 115)) - 3820)**2
        + (x[0]*m.exp(x[1]/(x[2] + 120)) - 3307)**2 + (x[0]*m.exp(x[1]/(x[2] + 125)) - 2872)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
