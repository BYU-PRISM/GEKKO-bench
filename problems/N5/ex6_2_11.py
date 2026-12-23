"""ex6_2_11

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  phase and chemical equilibrium, Gibbs energy minimization
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 1 equation, 0 slacks
Model:        3 variables, 1 constraint (1 equalities), 6 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: log division
Reference:    -2.6823978021e-06, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex6_2_11.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.00565, lb=1e-06, ub=1))
    x.append(m.Var(0.99054, lb=1e-06, ub=1))
    x.append(m.Var(0.00381, lb=1e-06, ub=1))
    m.Equation(x[0] + x[1] + x[2] == 1)
    m.Minimize(1.04055250396734*x[0] - 2.24199441248417*x[1] + 3.1618173099828*x[2]
        + (15.3261663216011*x[0] + 23.2043471859416*x[1] + 6.69678129464404*x[2])*m.log(2.1055*x[0] + 3.1878*x[1] + 0.92*x[2])
        + 6.4661663216011*(x[0]*m.log(x[0]/(2.1055*x[0] + 3.1878*x[1] + 0.92*x[2])))
        + 12.2043471859416*(x[1]*m.log(x[1]/(2.1055*x[0] + 3.1878*x[1] + 0.92*x[2])))
        + 0.696781294644034*(x[2]*m.log(x[2]/(2.1055*x[0] + 3.1878*x[1] + 0.92*x[2])))
        + 9.86*(x[0]*m.log(x[0]/(1.972*x[0] + 2.4*x[1] + 1.4*x[2])))
        + 12*(x[1]*m.log(x[1]/(1.972*x[0] + 2.4*x[1] + 1.4*x[2])))
        + 7*(x[2]*m.log(x[2]/(1.972*x[0] + 2.4*x[1] + 1.4*x[2])))
        + (1.972*x[0] + 2.4*x[1] + 1.4*x[2])*m.log(1.972*x[0] + 2.4*x[1] + 1.4*x[2])
        + 1.972*(x[0]*m.log(x[0]/(1.972*x[0] + 0.283910843616504*x[1] + 3.02002220174195*x[2])))
        + 2.4*(x[1]*m.log(x[1]/(1.45991339466884*x[0] + 2.4*x[1] + 0.415073537580851*x[2])))
        + 1.4*(x[2]*m.log(x[2]/(0.602183324335333*x[0] + 0.115623371371275*x[1] + 1.4*x[2])))
        - 17.2981663216011*(x[0]*m.log(x[0])) - 25.6043471859416*(x[1]*m.log(x[1]))
        - 8.09678129464404*(x[2]*m.log(x[2])))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
