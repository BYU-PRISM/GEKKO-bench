"""st_e03

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  11 variables (0 integer), 7 equations, 1 slack
Model:        10 variables, 7 constraints (6 equalities), 16 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; nonlinear constraints
Reference:    -1161.336602, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       st_e03.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1, lb=1, ub=5000))
    x.append(m.Var(1, lb=1, ub=2000))
    x.append(m.Var(0, lb=0, ub=120))
    x.append(m.Var(85, lb=85, ub=93))
    x.append(m.Var(3, lb=3, ub=12))
    x.append(m.Var(1.2, lb=1.2, ub=4))
    x.append(m.Var(90, lb=90, ub=95))
    x.append(m.Var(1, lb=1, ub=16000))
    x.append(m.Var(0, lb=0, ub=2000))
    x.append(m.Var(145, lb=145, ub=162))
    m.Equation(x[6] - 0.325*x[3] + 0.038*x[4]**2 - 1.098*x[4] == 57.425)
    m.Equation(x[0]*x[5]*x[3] + 1000*(x[2]*x[3]) - 98000*x[2] == 0)
    m.Equation(x[7] + x[8] - x[1]*x[4] == 0)
    m.Equation(0.13167*(x[4]*x[1]) - x[0] + 1.12*x[1] - 0.00667*(x[4]**2*x[1]) >= 0)
    m.Equation(x[1] - 1.22*x[0] + x[8] == 0)
    m.Equation(x[5] + 0.222*x[9] == 35.82)
    m.Equation(3*x[6] - x[9] == 133)
    m.Minimize(5.04*x[1] + 10*x[2] + 0.035*x[7] + 3.36*x[8] - 0.063*(x[0]*x[6]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
