"""hatfldd

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  exponential fitting test problem from the OPTIMA user manual
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 0 equations, 0 slacks
Model:        3 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: exp
Reference:    6.61511391864e-08, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       hatfldd.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1))
    x.append(m.Var(-1))
    x.append(m.Var(0))
    m.Minimize((m.exp(0.2*x[2]) - x[0]*m.exp(0.2*x[1]) + 1.751)**2
        + (m.exp(0.3*x[2]) - x[0]*m.exp(0.3*x[1]) + 1.561)**2
        + (m.exp(0.4*x[2]) - x[0]*m.exp(0.4*x[1]) + 1.391)**2
        + (m.exp(0.5*x[2]) - x[0]*m.exp(0.5*x[1]) + 1.239)**2
        + (m.exp(0.6*x[2]) - x[0]*m.exp(0.6*x[1]) + 1.103)**2
        + (m.exp(0.7*x[2]) - x[0]*m.exp(0.7*x[1]) + 0.981)**2
        + (m.exp(0.75*x[2]) - x[0]*m.exp(0.75*x[1]) + 0.925)**2
        + (m.exp(0.8*x[2]) - x[0]*m.exp(0.8*x[1]) + 0.8721)**2
        + (m.exp(0.85*x[2]) - x[0]*m.exp(0.85*x[1]) + 0.8221)**2
        + (m.exp(0.9*x[2]) - x[0]*m.exp(0.9*x[1]) + 0.7748)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
