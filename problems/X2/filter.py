"""filter

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 1 equation, 0 slacks
Model:        2 variables, 1 constraint (1 equalities), 1 linear or quadratic nonzero
Features:     nonconvex; equality constraints only; nonlinear constraints; functions: log division powers
Reference:    8685.277077, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       filter.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(10, lb=10))
    x.append(m.Var(900, lb=900))
    m.Equation(x[1] - 2100*m.log10(41.1522633744856/x[0]) == 0)
    m.Minimize(116*(10000000/((x[1]/x[0] + 10)*(1440*x[1] - 288000)))**0.86 + 47300*x[1]/(x[1] - 200) - 47300)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
