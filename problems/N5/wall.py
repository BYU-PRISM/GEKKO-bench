"""wall

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 6 equations, 0 slacks
Model:        6 variables, 6 constraints (6 equalities), 11 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints; nonlinear constraints; functions:
              division; wide coefficient range (2e+07)
Reference:    -20833.3333333, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       wall.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(6)]
    m.Equation(x[0]*x[1] == 1)
    m.Equation(x[2]/x[0]/x[3] == 4.8)
    m.Equation(x[4]/x[1]/x[5] == 0.98)
    m.Equation(x[5]*x[3] == 1)
    m.Equation(x[0] - x[1] + 1e-07*x[2] - 1e-05*x[4] == 0)
    m.Equation(2*x[0] - 2*x[1] + 1e-07*x[2] - 0.01*x[3] - 1e-05*x[4] + 0.01*x[5] == 0)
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
