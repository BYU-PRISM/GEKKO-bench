"""spiral

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear minmax problem
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 2 equations, 2 slacks
Model:        3 variables, 2 constraints (0 equalities), 3 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions:
              trigonometric sqrt
Reference:    -4.98861005856e-09, local (Ipopt on the source file)
Checked:      model equals the source; not solved in the time limit
Source:       spiral.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1.41831))
    x.append(m.Var(-4.79462))
    x.append(m.Var(1))
    m.Equation((x[0] - m.sqrt(x[0]*x[0] + x[1]*x[1])*m.cos(m.sqrt(x[0]*x[0] + x[1]*x[1])))*(x[0] - m.sqrt(x[0]*x[0] + x[1]*x[1])*m.cos(m.sqrt(x[0]*x[0] + x[1]*x[1])))
        - x[2] + 0.005*(x[0]*x[0]) + 0.005*(x[1]*x[1]) <= 0)
    m.Equation((x[1] - m.sqrt(x[0]*x[0] + x[1]*x[1])*m.sin(m.sqrt(x[0]*x[0] + x[1]*x[1])))*(x[1] - m.sqrt(x[0]*x[0] + x[1]*x[1])*m.sin(m.sqrt(x[0]*x[0] + x[1]*x[1])))
        - x[2] + 0.005*(x[0]*x[0]) + 0.005*(x[1]*x[1]) <= 0)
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
