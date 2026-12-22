"""snake

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  This bivariate problem features a very nonconvex feasible region limited by two nearly parallel
              sine curves
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 2 equations, 2 slacks
Model:        2 variables, 2 constraints (0 equalities), 4 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions:
              trigonometric
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       snake.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1))
    x.append(m.Var(5))
    m.Equation(m.sin(x[0]) - x[1] <= 0)
    m.Equation(0.0001*x[0] - x[1] + m.sin(x[0]) >= 0)
    m.Minimize(x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
