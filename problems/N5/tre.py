"""tre

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only
Reference:    -7.87483919851e-07, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       tre.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-1.1, lb=-5, ub=5))
    x.append(m.Var(0.1, lb=-5, ub=5))
    m.Minimize(x[0]**4 + 4*x[0]**3 + 4*x[0]**2 + x[1]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
