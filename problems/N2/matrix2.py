"""matrix2

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Find the pair of 2 by 2 symmetric matrices that are closest in Frobenius norm, subject to the
              first (X) being positive semidefinite and the second (Y) being negative
Type:         NLP, minimize
Solver size:  8 variables (0 integer), 2 equations, 2 slacks
Model:        6 variables, 2 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; quadratic constraints
Reference:    -1.1e-09, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       matrix2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1, lb=0))
    x.append(m.Var(1))
    x.append(m.Var(1, lb=0))
    x.append(m.Var(1, ub=0))
    x.append(m.Var(1))
    x.append(m.Var(1, ub=0))
    m.Equation(x[0]*x[2] - x[1]**2 >= 0)
    m.Equation(x[3]*x[5] - x[4]**2 <= 0)
    m.Minimize((x[0] - x[3])**2 + 2*(x[1] - x[4])**2 + (x[2] - x[5])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
