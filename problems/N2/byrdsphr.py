"""byrdsphr

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Minimize a linear function in the intersection of two spheres
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 2 equations, 0 slacks
Model:        3 variables, 2 constraints (2 equalities), 3 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    -4.68330013267, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       byrdsphr.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(5))
    x.append(m.Var(0.0001))
    x.append(m.Var(-0.0001))
    m.Equation(x[0]**2 + x[1]**2 + x[2]**2 == 9)
    m.Equation((x[0] - 1)**2 + x[1]**2 + x[2]**2 == 9)
    m.Minimize(-x[0] - x[1] - x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
