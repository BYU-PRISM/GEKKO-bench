"""s324

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  nonlinear programming test problem
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 3 equations, 3 slacks
Model:        2 variables, 3 constraints (0 equalities), 1 linear or quadratic nonzero
Features:     nonconvex; inequality constraints only; quadratic constraints
Reference:    4.99999994007, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       s324.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(2) for _ in range(2)]
    m.Equation(x[0]*x[1] >= 25)
    m.Equation(x[0]**2 + x[1]**2 >= 25)
    m.Equation(x[0] >= 2)
    m.Minimize(0.01*x[0]**2 + x[1]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
