"""alsotame

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Another simple constrained problem
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 3 equations, 0 slacks
Model:        2 variables, 3 constraints (3 equalities), 2 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; nonlinear constraints; functions: exp
              trigonometric; two-sided rows
Reference:    0.0820849874126, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       alsotame.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(2)]
    m.Equation(m.sin(x[1] - x[0] - 1) == 0)
    r0 = m.Var(0, lb=-2, ub=2)
    m.Equation(r0 == x[0])
    r1 = m.Var(0, lb=-1.5, ub=1.5)
    m.Equation(r1 == x[1])
    m.Minimize(m.exp(x[0] - 2*x[1]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
