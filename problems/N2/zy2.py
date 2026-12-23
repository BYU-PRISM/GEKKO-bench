"""zy2

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  simple three variables program
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 2 equations, 1 slack
Model:        3 variables, 2 constraints (1 equalities), 4 linear or quadratic nonzeros
Features:     convexity not established; quadratic constraints; two-sided rows
Reference:    1.99999986004, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       zy2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.1, lb=0) for _ in range(2)]
    x.append(m.Var(3, lb=0))
    r0 = m.Var(4, lb=4, ub=10)
    m.Equation(r0 == x[0]**2 + x[1]**2 + x[2]**2)
    m.Equation(x[2] <= 5)
    m.Minimize(11*x[0] + x[1] + x[2] + x[0]**3 - 6*x[0]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
