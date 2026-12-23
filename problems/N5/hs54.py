"""hs54

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  nonlinear programming test problem
Type:         NLP, minimize
Solver size:  12 variables (0 integer), 7 equations, 0 slacks
Model:        6 variables, 7 constraints (7 equalities), 8 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: exp; two-sided rows
Reference:    -1.000000014, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs54.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(6000))
    x.append(m.Var(1.5))
    x.append(m.Var(4000000))
    x.append(m.Var(2))
    x.append(m.Var(0.003))
    x.append(m.Var(50000000))
    d0 = m.Intermediate(2.1258503401360546e-14*(((x[0] - 1000000)**2/64000000000000 + (x[0] - 10000)*(x[1] - 1)/20000 + (x[1] - 1)**2)*(x[2] - 2000000)**2)
        + 0.0004*(x[3] - 10)**2 + 400*(x[4] - 0.001)**2 + 4e-18*(x[5] - 100000000)**2)
    m.Equation(x[0] + 4000*x[1] == 17600)
    r0 = m.Var(0, lb=0, ub=20000)
    m.Equation(r0 == x[0])
    r1 = m.Var(0, lb=-10, ub=10)
    m.Equation(r1 == x[1])
    r2 = m.Var(0, lb=0, ub=10000000)
    m.Equation(r2 == x[2])
    r3 = m.Var(0, lb=0, ub=20)
    m.Equation(r3 == x[3])
    r4 = m.Var(0, lb=-1, ub=1)
    m.Equation(r4 == x[4])
    r5 = m.Var(0, lb=0, ub=200000000)
    m.Equation(r5 == x[5])
    m.Minimize(-m.exp(-(d0/2)))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
