"""bt12

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 3 equations, 0 slacks
Model:        5 variables, 3 constraints (3 equalities), 3 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    6.18811881143, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       bt12.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(15.811))
    x.append(m.Var(1.5811))
    x.append(m.Var(0))
    x.append(m.Var(15.083))
    x.append(m.Var(3.7164))
    m.Equation(x[0] + x[1] - x[2]**2 == 25)
    m.Equation(x[0]**2 + x[1]**2 - x[3]**2 == 25)
    m.Equation(x[0] - x[4]**2 == 2)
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
