"""gold

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  standard test function
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only
Reference:    2.99999910001, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       gold.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.5, lb=-2, ub=2))
    x.append(m.Var(-0.5, lb=-2, ub=2))
    m.Minimize(((x[0] + x[1] + 1)**2*(3*x[0]**2 - 14*x[0] - 14*x[1] + 6*(x[0]*x[1]) + 3*x[1]**2 + 19) + 1)*((2*x[0] - 3*x[1])**2*(12*x[0]**2 - 32*x[0] + 48*x[1] - 36*(x[0]*x[1]) + 27*x[1]**2 + 18) + 30))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
