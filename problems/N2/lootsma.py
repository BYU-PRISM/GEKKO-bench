"""lootsma

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  example by F. A. Lootsma in ``Constrained optimization via penalty functions'' Philips Res.
              Repts., Vol. 23, pp. 408-423, 1968. N.B
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 3 equations, 3 slacks
Model:        3 variables, 3 constraints (0 equalities), 3 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; quadratic constraints
Reference:    1.41421343357, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       lootsma.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(2)]
    x.append(m.Var(3, lb=0))
    m.Equation(x[2]**2 - x[0]**2 - x[1]**2 >= 0)
    m.Equation(x[0]**2 + x[1]**2 + x[2]**2 >= 4)
    m.Equation(x[2] <= 5)
    m.Minimize(11*x[0] + x[2] + x[0]**3 - 6*x[0]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
