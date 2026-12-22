"""st_e36

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  3 variables (1 integer), 2 equations, 1 slack
Model:        2 variables, 2 constraints (1 equalities), 0 linear or quadratic nonzeros
Features:     nonconvex; mixed integer; nonlinear constraints; functions: exp
Reference:    -246.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_e36.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(3, lb=3, ub=5.5))
    x.append(m.Var(15, lb=15, ub=25, integer=integer))
    m.Equation((x[0]**2 - 6*x[0] + 0.8*x[1] - 11)*((3.25*x[0] - 0.62*x[1])**2 + (0.2*x[1] + x[0] - 6.35)**2)*((3.55*x[0] - 0.66*x[1])**2 + (0.2*x[1] + x[0] - 6.85)**2)*((3.6*x[0] - 0.7*x[1])**2 + (0.2*x[1] + x[0] - 7.1)**2)*((3.8*x[0] - 0.82*x[1])**2 + (0.2*x[1] + x[0] - 7.9)**2) == 0)
    m.Equation(0.6*x[1] - 0.2*(x[0]*x[1]) + m.exp(x[0] - 3) <= 1)
    m.Minimize(2*x[0]**2 + 0.008*x[1]**3 - 3.2*(x[0]*x[1]) - 2*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
