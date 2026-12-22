"""himmelbd

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  2 variables problem by Himmelblau
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 2 equations, 0 slacks
Model:        2 variables, 2 constraints (2 equalities), 3 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; no objective (feasibility); quadratic constraints
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; not solved in the time limit
Source:       himmelbd.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(2)]
    m.Equation(12*x[1] + x[0]**2 == 1)
    m.Equation(84*x[0] + 2324*x[1] + 49*x[0]**2 + 49*x[1]**2 == 681)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
