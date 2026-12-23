"""himmelbe

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  3 variables problem by Himmelblau
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 3 equations, 0 slacks
Model:        3 variables, 3 constraints (3 equalities), 3 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; no objective (feasibility); quadratic constraints
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       himmelbe.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-1.2))
    x += [m.Var(2) for _ in range(2)]
    m.Equation(0.25*(x[0] + x[1])**2 - x[2] == 0)
    m.Equation(-x[0] == -1)
    m.Equation(-x[1] == -1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
