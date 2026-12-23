"""hs084

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 84 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  8 variables (0 integer), 3 equations, 0 slacks
Model:        5 variables, 3 constraints (3 equalities), 4 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints; two-sided rows
Reference:    -5280335.24526, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs084.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(2.52, lb=0, ub=1000))
    x.append(m.Var(2, lb=1.2, ub=2.4))
    x.append(m.Var(37.5, lb=20, ub=60))
    x.append(m.Var(9.25, lb=9, ub=9.3))
    x.append(m.Var(6.8, lb=6.5, ub=7))
    r0 = m.Var(0, lb=0, ub=294000)
    m.Equation(r0 == 2931.1506*(x[0]*x[1]) - 145421.402*x[0] - 40.427932*(x[0]*x[2]) + 5106.192*(x[0]*x[3])
        + 15711.36*(x[0]*x[4]))
    r1 = m.Var(0, lb=0, ub=294000)
    m.Equation(r1 == 4360.53352*(x[0]*x[1]) - 155011.1084*x[0] + 12.9492344*(x[0]*x[2]) + 10236.884*(x[0]*x[3])
        + 13176.786*(x[0]*x[4]))
    r2 = m.Var(0, lb=0, ub=277200)
    m.Equation(r2 == 7390.68412*(x[0]*x[1]) - 326669.5104*x[0] - 27.8986976*(x[0]*x[2]) + 16643.076*(x[0]*x[3])
        + 30988.146*(x[0]*x[4]))
    m.Minimize(8720288.849*x[0] - 150512.5253*(x[0]*x[1]) + 156.6950325*(x[0]*x[2]) - 476470.3222*(x[0]*x[3])
        - 729482.8271*(x[0]*x[4]) + 24345)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
