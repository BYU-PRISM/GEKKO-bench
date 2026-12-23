"""ex4_1_8

Set:          X2, MINLPLib
Application:  univariate polynomial with several minima
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 1 equation, 0 slacks
Model:        2 variables, 1 constraint (1 equalities), 2 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; nonlinear constraints
Reference:    -16.73889318, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex4_1_8.nl
Also in:      N5/ex4_1_8
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.7175, lb=0, ub=2))
    x.append(m.Var(1.47, lb=0, ub=3))
    m.Equation(-x[1] - 2*x[0]**4 == -2)
    m.Minimize(x[1]**2 - 12*x[0] - 7*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
