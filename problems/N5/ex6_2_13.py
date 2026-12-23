"""ex6_2_13

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  phase and chemical equilibrium, Gibbs energy minimization
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 3 equations, 0 slacks
Model:        6 variables, 3 constraints (3 equalities), 12 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: log division
Reference:    -0.216209446868, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex6_2_13.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.0739, lb=1e-07, ub=0.08))
    x.append(m.Var(0.0061, lb=1e-07, ub=0.08))
    x.append(m.Var(0.2773, lb=1e-07, ub=0.3))
    x.append(m.Var(0.0227, lb=1e-07, ub=0.3))
    x.append(m.Var(0.5731, lb=1e-07, ub=0.62))
    x.append(m.Var(0.0469, lb=1e-07, ub=0.62))
    m.Equation(x[0] + x[1] == 0.08)
    m.Equation(x[2] + x[3] == 0.3)
    m.Equation(x[4] + x[5] == 0.62)
    m.Minimize(1.79175946922805*x[2] - 0.80323071133189*x[0] - 0.80323071133189*x[1] + 1.79175946922805*x[3]
        + 0.752006*x[4] + 0.752006*x[5] + x[0]*m.log(x[0]/(3*x[0] + 6*x[2] + x[4]))
        + x[2]*m.log(x[2]/(3*x[0] + 6*x[2] + x[4])) + x[4]*m.log(x[4]/(3*x[0] + 6*x[2] + x[4]))
        + (3*x[0] + 6*x[2] + 1.6*x[4])*m.log(3*x[0] + 6*x[2] + 1.6*x[4])
        + 2*(x[0]*m.log(x[0]/(2.00000019368913*x[0] + 4.64593*x[2] + 0.480353*x[4])))
        + x[0]*m.log(x[0]/(1.00772874182154*x[0] + 0.724703350369523*x[2] + 0.947722362492017*x[4]))
        + 6*(x[2]*m.log(x[2]/(3.36359157977228*x[0] + 6*x[2] + 1.13841069150863*x[4])))
        + 1.6*(x[4]*m.log(x[4]/(1.6359356134845*x[0] + 3.39220996773471*x[2] + 1.6*x[4])))
        + x[1]*m.log(x[1]/(3*x[1] + 6*x[3] + x[5])) + x[3]*m.log(x[3]/(3*x[1] + 6*x[3] + x[5]))
        + x[5]*m.log(x[5]/(3*x[1] + 6*x[3] + x[5]))
        + (3*x[1] + 6*x[3] + 1.6*x[5])*m.log(3*x[1] + 6*x[3] + 1.6*x[5])
        + 2*(x[1]*m.log(x[1]/(2.00000019368913*x[1] + 4.64593*x[3] + 0.480353*x[5])))
        + x[1]*m.log(x[1]/(1.00772874182154*x[1] + 0.724703350369523*x[3] + 0.947722362492017*x[5]))
        + 6*(x[3]*m.log(x[3]/(3.36359157977228*x[1] + 6*x[3] + 1.13841069150863*x[5])))
        + 1.6*(x[5]*m.log(x[5]/(1.6359356134845*x[1] + 3.39220996773471*x[3] + 1.6*x[5])))
        - 3*(x[0]*m.log(x[0])) - 6*(x[2]*m.log(x[2])) - 1.6*(x[4]*m.log(x[4])) - 3*(x[1]*m.log(x[1]))
        - 6*(x[3]*m.log(x[3])) - 1.6*(x[5]*m.log(x[5])))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
