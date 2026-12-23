"""least

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  statistical estimation
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 0 equations, 0 slacks
Model:        3 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: exp
Reference:    14085.1398489, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       least.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(500))
    x.append(m.Var(-150))
    x.append(m.Var(-0.2, lb=-5, ub=5))
    m.Minimize((127 - x[1]*m.exp(-(5*x[2])) - x[0])**2 + (151 - x[1]*m.exp(-(3*x[2])) - x[0])**2
        + (379 - x[1]*m.exp(-x[2]) - x[0])**2 + (421 - x[1]*m.exp(5*x[2]) - x[0])**2
        + (460 - x[1]*m.exp(3*x[2]) - x[0])**2 + (426 - x[1]*m.exp(x[2]) - x[0])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
