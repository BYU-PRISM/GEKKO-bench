"""hs8

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  nonlinear programming test problem
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 2 equations, 0 slacks
Model:        2 variables, 2 constraints (2 equalities), 0 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    -1.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs8.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(2))
    x.append(m.Var(1))
    m.Equation(x[0]*x[0] + x[1]*x[1] == 25)
    m.Equation(x[0]*x[1] == 9)
    m.Minimize(-1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
