"""himmelbb

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  2 variables problem by Himmelblau
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained
Reference:    -9.89310183009e-09, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       himmelbb.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-1.2))
    x.append(m.Var(1))
    m.Minimize((x[0]*x[1]*(1 - x[0])*(1 - x[1] - x[0]*(1 - x[0]**5)))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
