"""hs083

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 83 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  8 variables (0 integer), 3 equations, 0 slacks
Model:        5 variables, 3 constraints (3 equalities), 1 linear or quadratic nonzero
Features:     nonconvex; equality constraints only; quadratic constraints; two-sided rows
Reference:    -30665.5388641, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs083.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(78, lb=78, ub=102))
    x += [m.Var(27, lb=27, ub=45) for _ in range(2)]
    x.append(m.Var(33, lb=33, ub=45))
    x.append(m.Var(27, lb=27, ub=45))
    r0 = m.Var(0, lb=-85.334407, ub=6.665593000000001)
    m.Equation(r0 == 0.0056858*(x[3]*x[2]) + 0.0006262*(x[0]*x[4]) - 0.0022053*(x[1]*x[2]))
    r1 = m.Var(9.48751, lb=9.48751, ub=29.48751)
    m.Equation(r1 == 0.0071317*(x[3]*x[2]) + 0.0029955*(x[0]*x[3]) + 0.0021813*x[1]**2)
    r2 = m.Var(10.699039, lb=10.699039, ub=15.699039)
    m.Equation(r2 == 0.0047026*(x[1]*x[2]) + 0.0012547*(x[0]*x[1]) + 0.0019085*(x[1]*x[4]))
    m.Minimize(37.293239*x[0] + 5.3578547*x[1]**2 + 0.8356891*(x[0]*x[2]) - 40792.141)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
