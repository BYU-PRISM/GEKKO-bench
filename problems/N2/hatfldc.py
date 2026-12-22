"""hatfldc

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  test problem from the OPTIMA user manual
Type:         NLP, minimize
Solver size:  7 variables (0 integer), 3 equations, 0 slacks
Model:        4 variables, 3 constraints (3 equalities), 3 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; two-sided rows
Reference:    -9.52320008407e-07, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hatfldc.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.9) for _ in range(4)]
    r0 = m.Var(0, lb=0, ub=10)
    m.Equation(r0 == x[0])
    r1 = m.Var(0, lb=0, ub=10)
    m.Equation(r1 == x[1])
    r2 = m.Var(0, lb=0, ub=10)
    m.Equation(r2 == x[2])
    m.Minimize((x[0] - 1)**2 + (x[2] - x[1]**2)**2 + (x[3] - x[2]**2)**2 + (x[3] - 1)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
