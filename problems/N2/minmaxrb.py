"""minmaxrb

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Rosenbrock-like nonlinear minmax problem
Type:         NLP, minimize
Solver size:  7 variables (0 integer), 4 equations, 4 slacks
Model:        3 variables, 4 constraints (0 equalities), 9 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; quadratic constraints
Reference:    -9.88551100375e-09, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       minmaxrb.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-1.2))
    x += [m.Var(1) for _ in range(2)]
    m.Equation(x[2] - 10*x[1] + 10*x[0]**2 >= 0)
    m.Equation(10*x[1] + x[2] - 10*x[0]**2 >= 0)
    m.Equation(x[0] + x[2] >= 1)
    m.Equation(x[2] - x[0] >= -1)
    m.Minimize(x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
