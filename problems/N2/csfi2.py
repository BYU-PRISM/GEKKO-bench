"""csfi2

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  7 variables (0 integer), 4 equations, 1 slack
Model:        5 variables, 4 constraints (3 equalities), 3 linear or quadratic nonzeros
Features:     convexity not established; quadratic constraints; nonlinear constraints; functions: division;
              two-sided rows
Reference:    55.0175786531, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       csfi2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.5, lb=7))
    x.append(m.Var(0.5, lb=0))
    x.append(m.Var(0.5, lb=45))
    x += [m.Var(0.5, lb=0) for _ in range(2)]
    m.Equation(117.370892*x[2]/(x[1]*x[0]) - x[3] == 0)
    m.Equation(0.020833333333333332*(x[0]**2*x[3]) - x[4] == 0)
    m.Equation(x[1]/x[0] <= 2)
    r0 = m.Var(200, lb=200, ub=250)
    m.Equation(r0 == x[0]*x[1])
    m.Minimize(x[4])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
