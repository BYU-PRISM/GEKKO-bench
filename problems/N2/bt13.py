"""bt13

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 2 equations, 1 slack
Model:        5 variables, 2 constraints (1 equalities), 2 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       bt13.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1))
    x.append(m.Var(2))
    x += [m.Var(3) for _ in range(2)]
    x.append(m.Var(228))
    m.Equation(x[0]**2 + (x[0] - 2*x[1])**2 + (x[1] - 3*x[2])**2 + (x[2] - 4*x[3])**2 - x[4]**2 == 0)
    m.Equation(x[4] >= 0)
    m.Minimize(x[4])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
