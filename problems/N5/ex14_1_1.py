"""ex14_1_1

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  system of nonlinear equations, all solutions
Type:         NLP, minimize
Solver size:  7 variables (0 integer), 4 equations, 4 slacks
Model:        3 variables, 4 constraints (0 equalities), 9 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints
Reference:    -9.76002897531e-09, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex14_1_1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=-5, ub=5) for _ in range(2)]
    x.append(m.Var(0))
    m.Equation(2*x[1]**2 - 42*x[0] - x[2] + 4*(x[0]*x[1]) + 4*x[0]**3 <= 14)
    m.Equation(42*x[0] - x[2] - 2*x[1]**2 - 4*(x[0]*x[1]) - 4*x[0]**3 <= -14)
    m.Equation(2*x[0]**2 - 26*x[1] - x[2] + 4*(x[0]*x[1]) + 4*x[1]**3 <= 22)
    m.Equation(26*x[1] - x[2] - 2*x[0]**2 - 4*(x[0]*x[1]) - 4*x[1]**3 <= -22)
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
