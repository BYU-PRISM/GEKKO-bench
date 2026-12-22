"""lsnnodoc

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  small network problem from the User's Guide to LSNNO (D. Tuyttens)
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 4 equations, 0 slacks
Model:        5 variables, 4 constraints (4 equalities), 10 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: exp
Reference:    123.112445924, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       lsnnodoc.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(4, lb=2, ub=4))
    x.append(m.Var(6, lb=6, ub=8))
    x.append(m.Var(2, lb=0, ub=5))
    x.append(m.Var(6))
    x.append(m.Var(4))
    m.Equation(x[0] + x[1] == 10)
    m.Equation(x[3] - x[0] - x[2] == 0)
    m.Equation(x[2] - x[1] + x[4] == 0)
    m.Equation(-x[3] - x[4] == -10)
    m.Minimize(x[1]*m.exp(x[0] + x[2]) + x[2]**2*x[3]**2 + (x[2] - x[4])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
