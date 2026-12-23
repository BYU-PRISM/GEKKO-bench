"""bearing

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  hydrostatic thrust bearing design
Type:         NLP, minimize
Solver size:  16 variables (0 integer), 12 equations, 3 slacks
Model:        13 variables, 12 constraints (9 equalities), 12 linear or quadratic nonzeros
Features:     infeasible; nonconvex; quadratic constraints; nonlinear constraints; functions: log powers
Reference:    infeasible (SCIP on the source file)
Checked:      model equals the source; same answer within the solver tolerance
Source:       bearing.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(6, lb=1, ub=16))
    x.append(m.Var(5, lb=1, ub=16))
    x.append(m.Var(6, lb=1, ub=16))
    x.append(m.Var(3, lb=1, ub=16))
    x.append(m.Var(1000, lb=1, ub=1000))
    x.append(m.Var(1.6, lb=0.0001))
    x.append(m.Var(1, lb=1))
    x.append(m.Var(50, ub=50))
    x.append(m.Var(600, lb=100))
    x.append(m.Var(1, lb=1))
    x.append(m.Var(0.0001, lb=0.0001))
    x.append(m.Var(0.01, lb=0.01))
    x.append(m.Var(0.3, lb=0.0001))
    m.Equation(10000*x[12] - 1.42857142857143*(x[3]*x[4]) == 0)
    m.Equation(10*(x[5]*x[6]) - 0.00968946189201592*(x[2]*(x[0]**4 - x[1]**4)) == 0)
    m.Equation(143.3076*(x[7]*x[3]) - 10000*x[5] == 0)
    m.Equation(3.1415927*(x[4]*(0.001*x[6])**3) - 6e-06*(x[2]*x[3]*x[10]) == 0)
    m.Equation(101000*(x[9]*x[10]) - 1.57079635*(x[4]*x[11]) == 0)
    m.Equation(m.log10(8.112*x[2] + 0.8) - 10964781961.4318*x[8]**(-3.55) == 0)
    m.Equation(0.0307*x[3]**2 - 0.3864*((0.0062831854*(x[0]*x[6]))**2*x[4]) <= 0)
    m.Equation(x[10] + m.log(x[1]) - m.log(x[0]) == 0)
    m.Equation(x[11] + x[1]**2 - x[0]**2 == 0)
    m.Equation(x[8] - 0.5*x[7] == 560)
    m.Equation(x[0] - x[1] >= 0)
    m.Equation(101000*x[9] - 15707.9635*x[11] <= 0)
    m.Minimize(x[5] + x[12])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
