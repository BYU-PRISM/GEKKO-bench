"""ex6_2_10

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  phase and chemical equilibrium, Gibbs energy minimization
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 3 equations, 0 slacks
Model:        6 variables, 3 constraints (3 equalities), 12 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: log division
Reference:    -3.05197613577, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex6_2_10.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.19863, lb=1e-07, ub=0.2))
    x.append(m.Var(0.00137, lb=1e-07, ub=0.2))
    x.append(m.Var(0.00428, lb=1e-07, ub=0.4))
    x.append(m.Var(0.39572, lb=1e-07, ub=0.4))
    x.append(m.Var(0.39922, lb=1e-07, ub=0.4))
    x.append(m.Var(0.00078, lb=1e-07, ub=0.4))
    m.Equation(x[0] + x[1] == 0.2)
    m.Equation(x[2] + x[3] == 0.4)
    m.Equation(x[4] + x[5] == 0.4)
    m.Minimize((15.3261663216011*x[0] + 23.2043471859416*x[2] + 6.69678129464404*x[4])*m.log(2.1055*x[0] + 3.1878*x[2] + 0.92*x[4])
        - 2.46348749603266*x[0] - 2.46348749603266*x[1] - 4.33155441248417*x[2] - 4.33155441248417*x[3]
        - 0.626542690017204*x[4] - 0.626542690017204*x[5]
        + 6.4661663216011*(x[0]*m.log(x[0]/(2.1055*x[0] + 3.1878*x[2] + 0.92*x[4])))
        + 12.2043471859416*(x[2]*m.log(x[2]/(2.1055*x[0] + 3.1878*x[2] + 0.92*x[4])))
        + 0.696781294644034*(x[4]*m.log(x[4]/(2.1055*x[0] + 3.1878*x[2] + 0.92*x[4])))
        + 9.86*(x[0]*m.log(x[0]/(1.972*x[0] + 2.4*x[2] + 1.4*x[4])))
        + 12*(x[2]*m.log(x[2]/(1.972*x[0] + 2.4*x[2] + 1.4*x[4])))
        + 7*(x[4]*m.log(x[4]/(1.972*x[0] + 2.4*x[2] + 1.4*x[4])))
        + (1.972*x[0] + 2.4*x[2] + 1.4*x[4])*m.log(1.972*x[0] + 2.4*x[2] + 1.4*x[4])
        + 1.972*(x[0]*m.log(x[0]/(1.972*x[0] + 0.283910843616504*x[2] + 3.02002220174195*x[4])))
        + 2.4*(x[2]*m.log(x[2]/(1.45991339466884*x[0] + 2.4*x[2] + 0.415073537580851*x[4])))
        + 1.4*(x[4]*m.log(x[4]/(0.602183324335333*x[0] + 0.115623371371275*x[2] + 1.4*x[4])))
        + (15.3261663216011*x[1] + 23.2043471859416*x[3] + 6.69678129464404*x[5])*m.log(2.1055*x[1] + 3.1878*x[3] + 0.92*x[5])
        + 6.4661663216011*(x[1]*m.log(x[1]/(2.1055*x[1] + 3.1878*x[3] + 0.92*x[5])))
        + 12.2043471859416*(x[3]*m.log(x[3]/(2.1055*x[1] + 3.1878*x[3] + 0.92*x[5])))
        + 0.696781294644034*(x[5]*m.log(x[5]/(2.1055*x[1] + 3.1878*x[3] + 0.92*x[5])))
        + 9.86*(x[1]*m.log(x[1]/(1.972*x[1] + 2.4*x[3] + 1.4*x[5])))
        + 12*(x[3]*m.log(x[3]/(1.972*x[1] + 2.4*x[3] + 1.4*x[5])))
        + 7*(x[5]*m.log(x[5]/(1.972*x[1] + 2.4*x[3] + 1.4*x[5])))
        + (1.972*x[1] + 2.4*x[3] + 1.4*x[5])*m.log(1.972*x[1] + 2.4*x[3] + 1.4*x[5])
        + 1.972*(x[1]*m.log(x[1]/(1.972*x[1] + 0.283910843616504*x[3] + 3.02002220174195*x[5])))
        + 2.4*(x[3]*m.log(x[3]/(1.45991339466884*x[1] + 2.4*x[3] + 0.415073537580851*x[5])))
        + 1.4*(x[5]*m.log(x[5]/(0.602183324335333*x[1] + 0.115623371371275*x[3] + 1.4*x[5])))
        - 17.2981663216011*(x[0]*m.log(x[0])) - 25.6043471859416*(x[2]*m.log(x[2]))
        - 8.09678129464404*(x[4]*m.log(x[4])) - 17.2981663216011*(x[1]*m.log(x[1]))
        - 25.6043471859416*(x[3]*m.log(x[3])) - 8.09678129464404*(x[5]*m.log(x[5])))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
