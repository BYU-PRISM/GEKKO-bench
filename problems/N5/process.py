"""process

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  alkylation process
Type:         NLP, minimize
Solver size:  10 variables (0 integer), 7 equations, 0 slacks
Model:        10 variables, 7 constraints (7 equalities), 17 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints; nonlinear constraints; functions:
              division
Reference:    -1161.33661189, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       process.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(3048, lb=0, ub=5000))
    x.append(m.Var(1745, lb=10, ub=2000))
    x.append(m.Var(12000, lb=0, ub=16000))
    x.append(m.Var(1974, lb=0, ub=2000))
    x.append(m.Var(89.2, lb=85, ub=93))
    x.append(m.Var(8, lb=3, ub=12))
    x.append(m.Var(3.6, lb=1.2, ub=4))
    x.append(m.Var(92.8, lb=90, ub=95))
    x.append(m.Var(110, lb=0, ub=120))
    x.append(m.Var(145, lb=145, ub=162))
    m.Equation(x[0] - x[1]*(0.13167*x[5] - 0.00667*x[5]**2 + 1.12) == 0)
    m.Equation(x[8] + (-(0.001*(x[0]*x[6]*x[4])))/(98 - x[4]) == 0)
    m.Equation(x[7] - 0.325*x[4] - 1.098*x[5] + 0.038*x[5]**2 == 57.425)
    m.Equation(x[5] - (x[2] + x[3])/x[1] == 0)
    m.Equation(1.22*x[0] - x[1] - x[3] == 0)
    m.Equation(x[6] + 0.222*x[9] == 35.82)
    m.Equation(x[9] - 3*x[7] == -133)
    m.Minimize(5.04*x[1] + 0.035*x[2] + 3.36*x[3] + 10*x[8] - 0.063*(x[0]*x[7]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
