"""powell

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  standard test function
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only
Reference:    -8.51250902798e-08, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       powell.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(3, lb=-4, ub=5))
    x.append(m.Var(-1, lb=-4, ub=5))
    x.append(m.Var(0, lb=-4, ub=5))
    x.append(m.Var(1, lb=-4, ub=5))
    m.Minimize((x[0] + 10*x[1])**2 + 5*(x[2] - x[3])**2 + (x[1] - 2*x[2])**4 + 10*(x[0] - x[3])**4)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
