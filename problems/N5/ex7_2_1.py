"""ex7_2_1

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  generalized geometric programming
Type:         NLP, minimize
Solver size:  21 variables (0 integer), 14 equations, 14 slacks
Model:        7 variables, 14 constraints (0 equalities), 16 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; quadratic constraints; nonlinear constraints; functions:
              division
Reference:    1227.22543674, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       ex7_2_1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1500, lb=1500, ub=2000))
    x.append(m.Var(3000, lb=3000, ub=3500))
    x.append(m.Var(90, lb=90, ub=95))
    x.append(m.Var(3, lb=3, ub=12))
    x.append(m.Var(1, lb=1, ub=120))
    x.append(m.Var(85, lb=85, ub=93))
    x.append(m.Var(145, lb=145, ub=162))
    m.Equation(0.0059553571*x[3]**2 - 0.1175625*x[3] + 0.88392857*x[1]/x[0] <= 1)
    m.Equation(1.1088*x[0]/x[1] + 0.1303533*x[0]/x[1]*x[3] - 0.0066033*x[0]/x[1]*x[3]**2 <= 1)
    m.Equation(0.017239878*x[2] - 0.019120592*x[3] - 0.0056595559*x[5] + 0.00066173269*x[3]**2 <= 1)
    m.Equation(56.85075/x[2] + 1.08702*x[3]/x[2] + 0.32175*x[5]/x[2] - 0.03762*x[3]**2/x[2] <= 1)
    m.Equation(0.006198*x[6] + 2462.3121*x[4]/x[1]/x[5] - 25.125634*x[4]/x[1] <= 1)
    m.Equation(161.18996/x[6] + 5000*x[4]/x[1]/x[6] - 489510*x[4]/x[1]/x[5]/x[6] <= 1)
    m.Equation(44.333333/x[2] + 0.33*x[6]/x[2] <= 1)
    m.Equation(0.819672*x[0]/x[1] + 0.819672/x[1] <= 1)
    m.Equation(24500*x[4]/x[1]/x[5] - 250*x[4]/x[1] <= 1)
    m.Equation(0.010204082*x[5] + 1.2244898e-05*x[1]/x[4]*x[5] <= 1)
    m.Equation(6.25e-05*x[0] - 7.625e-05*x[1] + 6.25e-05*(x[0]*x[3]) <= 1)
    m.Equation(1.22*x[1]/x[0] - x[3] + 1/x[0] <= 1)
    m.Equation(0.022556*x[2] - 0.007595*x[6] <= 1)
    m.Equation(0.00061*x[1] - 0.0005*x[0] <= 1)
    m.Minimize(1.715*x[0] + 4.0565*x[1] + 10*x[4] + 0.035*(x[0]*x[3]) - 0.063*(x[1]*x[2]) + 3000)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
