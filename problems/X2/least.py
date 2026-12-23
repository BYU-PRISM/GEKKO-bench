"""least

Set:          X2, MINLPLib
Application:  Statistics
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 0 equations, 0 slacks
Model:        3 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     nonconvex; bounds only; functions: exp
Reference:    0.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       least.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(500))
    x.append(m.Var(-150))
    x.append(m.Var(-0.2, lb=-5, ub=5))
    m.Minimize((127 - m.exp(-(5*x[2]))*x[1] - x[0])**2 + (151 - m.exp(-(3*x[2]))*x[1] - x[0])**2
        + (379 - m.exp(-x[2])*x[1] - x[0])**2 + (421 - m.exp(5*x[2])*x[1] - x[0])**2
        + (460 - m.exp(3*x[2])*x[1] - x[0])**2 + (426 - m.exp(x[2])*x[1] - x[0])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
