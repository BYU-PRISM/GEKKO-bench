"""ex14_1_4

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  system of nonlinear equations, all solutions
Type:         NLP, minimize
Solver size:  7 variables (0 integer), 4 equations, 4 slacks
Model:        3 variables, 4 constraints (0 equalities), 13 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions: exp
              trigonometric
Reference:    -7.68229878647e-09, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex14_1_4.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.25, lb=0.25, ub=1))
    x.append(m.Var(1.5, lb=1.5, ub=6.28))
    x.append(m.Var(0))
    m.Equation(0.5*m.sin(x[0]*x[1]) - 0.5*x[0] - 0.0795774703703634*x[1] - x[2] <= 0)
    m.Equation(0.865255957591193*x[1] - 5.4365636*x[0] - x[2] + 0.920422529629637*m.exp(2*x[0]) <= 2.5019678106022)
    m.Equation(0.5*x[0] + 0.0795774703703634*x[1] - x[2] - 0.5*m.sin(x[0]*x[1]) <= 0)
    m.Equation(5.4365636*x[0] - 0.865255957591193*x[1] - x[2] - 0.920422529629637*m.exp(2*x[0]) <= -2.5019678106022)
    m.Minimize(x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
