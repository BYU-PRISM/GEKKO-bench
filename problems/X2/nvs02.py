"""nvs02

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  8 variables (5 integer), 3 equations, 0 slacks
Model:        8 variables, 3 constraints (3 equalities), 3 linear or quadratic nonzeros
Features:     nonconvex; mixed integer; equality constraints only; quadratic constraints
Reference:    5.964184523, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       nvs02.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(100, lb=0, ub=200, integer=integer) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=92))
    x.append(m.Var(90, lb=90, ub=110))
    x.append(m.Var(20, lb=20, ub=25))
    m.Equation(x[5] - 0.0056858*(x[3]*x[2]) - 0.0006262*(x[0]*x[4]) + 0.0022053*(x[1]*x[2]) == 85.334407)
    m.Equation(x[6] - 0.0071317*(x[3]*x[2]) - 0.0029955*(x[0]*x[3]) - 0.0021813*x[1]**2 == 80.51249)
    m.Equation(x[7] - 0.0047026*(x[1]*x[2]) - 0.0012547*(x[0]*x[1]) - 0.0019085*(x[1]*x[4]) == 9.300961)
    m.Minimize(9.99999999999999e-05*(5.3578547*x[1]**2 + 0.8356891*(x[0]*x[2]) + 37.293239*x[0]) + 5.9207859)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
