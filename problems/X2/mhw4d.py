"""mhw4d

Set:          X2, MINLPLib
Application:  Test Problem
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 3 equations, 0 slacks
Model:        5 variables, 3 constraints (3 equalities), 3 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints; nonlinear constraints
Reference:    0.02931083072, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       mhw4d.nl
Also in:      N5/mhw4d
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-1))
    x.append(m.Var(2))
    x.append(m.Var(1))
    x += [m.Var(-2) for _ in range(2)]
    m.Equation(x[0] + x[1]**2 + x[2]**3 == 6.24264068711929)
    m.Equation(x[1] + x[4] - x[2]**2 == 0.82842712474619)
    m.Equation(x[0]*x[3] == 2)
    m.Minimize((x[0] - 1)**2 + (x[0] - x[1])**2 + (x[1] - x[2])**3 + (x[2] - x[4])**4 + (x[4] - x[3])**4)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
