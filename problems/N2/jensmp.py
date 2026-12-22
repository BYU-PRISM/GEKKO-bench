"""jensmp

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  The Jennrich and Sampson problem
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: exp
Reference:    124.362181456, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       jensmp.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.3))
    x.append(m.Var(0.4))
    m.Minimize((4 - m.exp(x[0]) - m.exp(x[1]))**2 + (6 - m.exp(2*x[0]) - m.exp(2*x[1]))**2
        + (8 - m.exp(3*x[0]) - m.exp(3*x[1]))**2 + (10 - m.exp(4*x[0]) - m.exp(4*x[1]))**2
        + (12 - m.exp(5*x[0]) - m.exp(5*x[1]))**2 + (14 - m.exp(6*x[0]) - m.exp(6*x[1]))**2
        + (16 - m.exp(7*x[0]) - m.exp(7*x[1]))**2 + (18 - m.exp(8*x[0]) - m.exp(8*x[1]))**2
        + (20 - m.exp(9*x[0]) - m.exp(9*x[1]))**2 + (22 - m.exp(10*x[0]) - m.exp(10*x[1]))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
