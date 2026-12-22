"""prob09

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 1 equation, 0 slacks
Model:        3 variables, 1 constraint (1 equalities), 2 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; nonlinear constraints
Reference:    -1.002562255e-13, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       prob09.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.999139149741104, lb=-2, ub=2))
    x.append(m.Var(0.998154959548312, lb=-2, ub=2))
    x.append(m.Var(2.28067255148468e-06, lb=-100, ub=100))
    m.Equation(100*(x[1] - x[0]**2)**2 - x[2] + (1 - x[0])**2 == 0)
    m.Minimize(x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
