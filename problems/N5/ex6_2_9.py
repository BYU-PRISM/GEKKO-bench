"""ex6_2_9

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  phase and chemical equilibrium, Gibbs energy minimization
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 2 equations, 0 slacks
Model:        4 variables, 2 constraints (2 equalities), 8 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: log division
Reference:    -0.0340661941066, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex6_2_9.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.4998, lb=1e-07, ub=0.5))
    x.append(m.Var(0.0002, lb=1e-07, ub=0.5))
    x.append(m.Var(0.0451, lb=1e-07, ub=0.5))
    x.append(m.Var(0.4549, lb=1e-07, ub=0.5))
    m.Equation(x[0] + x[1] == 0.5)
    m.Equation(x[2] + x[3] == 0.5)
    m.Minimize(2.8555953099828*x[2] - 1.36551138119385*x[0] - 1.36551138119385*x[1] + 2.8555953099828*x[3]
        + (31.4830434782609*x[0] + 6*x[2])*m.log(4.8274*x[0] + 0.92*x[2])
        + 11.5030434782609*(x[0]*m.log(x[0]/(4.8274*x[0] + 0.92*x[2])))
        + 20.98*(x[0]*m.log(x[0]/(4.196*x[0] + 1.4*x[2]))) + 7*(x[2]*m.log(x[2]/(4.196*x[0] + 1.4*x[2])))
        + (4.196*x[0] + 1.4*x[2])*m.log(4.196*x[0] + 1.4*x[2])
        + 1.62*(x[0]*m.log(x[0]/(7.52678200680961*x[0] + 0.443737968424621*x[2])))
        + 0.848*(x[0]*m.log(x[0]/(7.52678200680961*x[0] + 0.443737968424621*x[2])))
        + 1.728*(x[0]*m.log(x[0]/(1.82245052351472*x[0] + 1.4300083598626*x[2])))
        + 1.4*(x[2]*m.log(x[2]/(0.504772348000588*x[0] + 1.4*x[2])))
        + (31.4830434782609*x[1] + 6*x[3])*m.log(4.8274*x[1] + 0.92*x[3])
        + 11.5030434782609*(x[1]*m.log(x[1]/(4.8274*x[1] + 0.92*x[3])))
        + 20.98*(x[1]*m.log(x[1]/(4.196*x[1] + 1.4*x[3]))) + 7*(x[3]*m.log(x[3]/(4.196*x[1] + 1.4*x[3])))
        + (4.196*x[1] + 1.4*x[3])*m.log(4.196*x[1] + 1.4*x[3])
        + 1.62*(x[1]*m.log(x[1]/(7.52678200680961*x[1] + 0.443737968424621*x[3])))
        + 0.848*(x[1]*m.log(x[1]/(7.52678200680961*x[1] + 0.443737968424621*x[3])))
        + 1.728*(x[1]*m.log(x[1]/(1.82245052351472*x[1] + 1.4300083598626*x[3])))
        + 1.4*(x[3]*m.log(x[3]/(0.504772348000588*x[1] + 1.4*x[3]))) - 35.6790434782609*(x[0]*m.log(x[0]))
        - 7.4*(x[2]*m.log(x[2])) - 35.6790434782609*(x[1]*m.log(x[1])) - 7.4*(x[3]*m.log(x[3])))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
