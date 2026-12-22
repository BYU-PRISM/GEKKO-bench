"""nvs05

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  13 variables (2 integer), 9 equations, 5 slacks
Model:        8 variables, 9 constraints (4 equalities), 6 linear or quadratic nonzeros
Features:     nonconvex; mixed integer; nonlinear constraints; functions: sqrt division
Reference:    5.470934108, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       nvs05.nl
Also in:      X1/nvs05
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=0.01, ub=200) for _ in range(2)]
    x += [m.Var(1, lb=1, ub=200, integer=integer) for _ in range(2)]
    x += [m.Var(1) for _ in range(2)]
    x.append(m.Var(2))
    x.append(m.Var(1))
    m.Equation(x[4] - 4243.28147100424/(x[0]*x[1]) == 0)
    m.Equation(x[6] - m.sqrt(0.25*x[1]**2 + (0.5*x[2] + 0.5*x[0])**2) == 0)
    m.Equation(x[5]
        - (2121.64073550212*x[1] + 59405.9405940594)*x[6]/(x[0]*x[1]*(0.0833333333333333*x[1]**2 + (0.5*x[2] + 0.5*x[0])**2)) == 0)
    m.Equation(x[7] - 0.5*x[1]/x[6] == 0)
    m.Equation(-m.sqrt(x[4]**2 + 2*(x[4]*x[5]*x[7]) + x[5]**2) >= -13600)
    m.Equation(-(504000/(x[2]**2*x[3])) >= -30000)
    m.Equation(0.0204744897959184*(m.sqrt(1000000000000000.0*(x[3]**3*x[2]*x[2]*x[3]**3))*(1 - 0.0282346219657891*x[2])) >= 6000)
    m.Equation(-(0.21952/(x[2]**3*x[3])) >= -0.25)
    m.Equation(x[3] - x[0] >= 0)
    m.Minimize(1.10471*(x[0]**2*x[1]) + 0.04811*(x[2]*x[3]*(x[1] + 14)))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
