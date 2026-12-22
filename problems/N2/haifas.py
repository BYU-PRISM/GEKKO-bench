"""haifas

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Truss Topology Design (t6-9)
Type:         NLP, minimize
Solver size:  16 variables (0 integer), 9 equations, 9 slacks
Model:        7 variables, 9 constraints (0 equalities), 19 linear or quadratic nonzeros
Features:     convex; inequality constraints only; quadratic constraints
Reference:    -0.450000009977, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       haifas.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(7)]
    m.Equation(x[3] + x[6] - 5*(x[0]*x[0]) >= 0)
    m.Equation(x[3] + x[6] - 3.2*(x[1]*x[1]) - 3.2*(x[1]*x[4]) - 0.8*(x[4]*x[4]) >= 0)
    m.Equation(x[3] + x[6] - 20*(x[3]*x[3]) + 40*(x[3]*x[4]) - 20*(x[4]*x[4]) >= 0)
    m.Equation(x[3] + x[6] - 3.2*(x[0]*x[0]) + 3.2*(x[0]*x[3]) - 0.8*(x[3]*x[3]) >= 0)
    m.Equation(x[3] + x[6] - 5*(x[1]*x[1]) >= 0)
    m.Equation(x[3] + x[6] - 3.2*(x[2]*x[2]) - 3.2*(x[2]*x[5]) - 0.8*(x[5]*x[5]) >= 0)
    m.Equation(x[3] + x[6] - 20*(x[4]*x[4]) + 40*(x[4]*x[5]) - 20*(x[5]*x[5]) >= 0)
    m.Equation(x[3] + x[6] - 3.2*(x[1]*x[1]) + 3.2*(x[1]*x[4]) - 0.8*(x[4]*x[4]) >= 0)
    m.Equation(x[3] + x[6] - 5*(x[2]*x[2]) >= 0)
    m.Minimize(x[6])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
