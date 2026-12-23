"""madsen

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear minmax problem
Type:         NLP, minimize
Solver size:  9 variables (0 integer), 6 equations, 6 slacks
Model:        3 variables, 6 constraints (0 equalities), 7 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; quadratic constraints; nonlinear constraints; functions:
              trigonometric
Reference:    0.616432393716, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       madsen.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(3))
    x += [m.Var(1) for _ in range(2)]
    m.Equation(x[2] - x[0]**2 - x[1]**2 - x[0]*x[1] >= 0)
    m.Equation(x[2] + x[0]**2 + x[1]**2 + x[0]*x[1] >= 0)
    m.Equation(x[2] - m.sin(x[0]) >= 0)
    m.Equation(x[2] + m.sin(x[0]) >= 0)
    m.Equation(x[2] - m.cos(x[1]) >= 0)
    m.Equation(x[2] + m.cos(x[1]) >= 0)
    m.Minimize(x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
