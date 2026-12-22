"""chi

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 2 equations, 0 slacks
Model:        2 variables, 2 constraints (2 equalities), 3 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: exp trigonometric; two-sided
              rows
Reference:    -43.3158623416, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       chi.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(2)]
    r0 = m.Var(0, lb=-30, ub=30)
    m.Equation(r0 == x[0])
    r1 = m.Var(0, lb=-10, ub=10)
    m.Equation(r1 == x[1])
    m.Minimize(x[0]**2 - 12*x[0] + 10*m.cos(3.141592653589793*x[0]/2) + 8*m.sin(15.707963267948966*x[0])
        - 0.4472135954999579*m.exp(-((x[1] - 0.5)**2/2)) + 11)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
