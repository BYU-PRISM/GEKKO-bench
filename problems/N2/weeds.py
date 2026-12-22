"""weeds

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear least squares problem with bounds arising from agriculture
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 0 equations, 0 slacks
Model:        3 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: exp division
Reference:    2.58727739529, best known (Gekko with APOPT, feasible in the source model)
Checked:      model equals the source; feasible, better than the previous reference
Source:       weeds.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(2)]
    x.append(m.Var(1, ub=3))
    d0 = m.Intermediate(m.exp(-x[1] - x[2]))
    d1 = m.Intermediate(m.exp(-x[1] - 2*x[2]))
    d2 = m.Intermediate(m.exp(-x[1] - 3*x[2]))
    d3 = m.Intermediate(m.exp(-x[1] - 4*x[2]))
    d4 = m.Intermediate(m.exp(-x[1] - 5*x[2]))
    d5 = m.Intermediate(m.exp(-x[1] - 6*x[2]))
    d6 = m.Intermediate(m.exp(-x[1] - 7*x[2]))
    d7 = m.Intermediate(m.exp(-x[1] - 8*x[2]))
    d8 = m.Intermediate(m.exp(-x[1] - 9*x[2]))
    d9 = m.Intermediate(m.exp(-x[1] - 10*x[2]))
    d10 = m.Intermediate(m.exp(-x[1] - 11*x[2]))
    d11 = m.Intermediate(m.exp(-x[1] - 12*x[2]))
    m.Minimize((5.308 - x[0]/(d0 + 1))**2 + (7.24 - x[0]/(d1 + 1))**2 + (9.638 - x[0]/(d2 + 1))**2
        + (12.866 - x[0]/(d3 + 1))**2 + (17.069 - x[0]/(d4 + 1))**2 + (23.192 - x[0]/(d5 + 1))**2
        + (31.443 - x[0]/(d6 + 1))**2 + (38.558 - x[0]/(d7 + 1))**2 + (50.156 - x[0]/(d8 + 1))**2
        + (62.948 - x[0]/(d9 + 1))**2 + (75.995 - x[0]/(d10 + 1))**2 + (91.972 - x[0]/(d11 + 1))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
