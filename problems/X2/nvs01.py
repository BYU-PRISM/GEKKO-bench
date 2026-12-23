"""nvs01

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  5 variables (2 integer), 3 equations, 2 slacks
Model:        3 variables, 3 constraints (1 equalities), 2 linear or quadratic nonzeros
Features:     nonconvex; mixed integer; nonlinear constraints; functions: sqrt division
Reference:    12.46966882, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       nvs01.nl
Also in:      X1/nvs01
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(100, lb=0, ub=200, integer=integer) for _ in range(2)]
    x.append(m.Var(100, lb=0, ub=100))
    m.Equation(420.169404664517*m.sqrt(x[0]**2 + 900) - x[2]*x[0]*x[1] == 0)
    m.Equation((18505.4769901875*x[1]**2 + 2960.87631843)/(x[0]**2 + 7200) - x[2] >= 0)
    m.Equation(-x[2] >= -100)
    m.Minimize(0.04712385*(m.sqrt(x[0]**2 + 900)*x[1]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
