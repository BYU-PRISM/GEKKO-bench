"""ex1222

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  6 variables (1 integer), 3 equations, 3 slacks
Model:        3 variables, 3 constraints (0 equalities), 6 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; inequality constraints only; nonlinear constraints; functions: exp
Reference:    1.076543083, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex1222.nl
Also in:      X1/ex1222
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0.2, lb=0.2, ub=1))
    x.append(m.Var(-1, lb=-2.22554, ub=-1))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    m.Equation(-x[1] - m.exp(x[0] - 0.2) <= 0)
    m.Equation(x[1] + 1.1*x[2] <= -1)
    m.Equation(x[0] - 1.2*x[2] <= 0)
    m.Minimize(5*(x[0] - 0.5)**2 - 0.7*x[2] + 0.8)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
