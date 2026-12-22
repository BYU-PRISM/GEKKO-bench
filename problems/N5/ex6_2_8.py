"""ex6_2_8

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  phase and chemical equilibrium, Gibbs energy minimization
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 1 equation, 0 slacks
Model:        3 variables, 1 constraint (1 equalities), 6 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: log
Reference:    -0.027006358849, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex6_2_8.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.7154, lb=1e-06, ub=1))
    x.append(m.Var(0.00336, lb=1e-06, ub=1))
    x.append(m.Var(0.28124, lb=1e-06, ub=1))
    m.Equation(x[0] + x[1] + x[2] == 1)
    m.Minimize(0.303602206615077*x[0] - 3.98949602721008*x[1] + 0.0423576909050935*x[2]
        + (10.4807341082197*x[0] + 38.5043409542885*x[1] + 8.73945638067505*x[2])*m.log(2.4088*x[0] + 8.8495*x[1] + 2.0086*x[2])
        + 0.240734108219679*(x[0]*m.log(x[0])) + 2.64434095428848*(x[1]*m.log(x[1]))
        + 0.399456380675047*(x[2]*m.log(x[2]))
        - 0.240734108219679*(x[0]*m.log(2.4088*x[0] + 8.8495*x[1] + 2.0086*x[2]))
        - 2.64434095428848*(x[1]*m.log(2.4088*x[0] + 8.8495*x[1] + 2.0086*x[2]))
        - 0.399456380675047*(x[2]*m.log(2.4088*x[0] + 8.8495*x[1] + 2.0086*x[2]))
        + 11.24*(x[0]*m.log(x[0])) + 36.86*(x[1]*m.log(x[1])) + 9.34*(x[2]*m.log(x[2]))
        - 11.24*(x[0]*m.log(2.248*x[0] + 7.372*x[1] + 1.868*x[2]))
        - 36.86*(x[1]*m.log(2.248*x[0] + 7.372*x[1] + 1.868*x[2]))
        - 9.34*(x[2]*m.log(2.248*x[0] + 7.372*x[1] + 1.868*x[2]))
        + (2.248*x[0] + 7.372*x[1] + 1.868*x[2])*m.log(2.248*x[0] + 7.372*x[1] + 1.868*x[2])
        + 2.248*(x[0]*m.log(x[0])) + 7.372*(x[1]*m.log(x[1])) + 1.868*(x[2]*m.log(x[2]))
        - 2.248*(x[0]*m.log(2.248*x[0] + 5.82088173817021*x[1] + 0.382446861901943*x[2]))
        - 7.372*(x[1]*m.log(0.972461133672523*x[0] + 7.372*x[1] + 1.1893141713454*x[2]))
        - 1.868*(x[2]*m.log(1.86752460515164*x[0] + 2.61699842799583*x[1] + 1.868*x[2]))
        - 12.7287341082197*(x[0]*m.log(x[0])) - 45.8763409542885*(x[1]*m.log(x[1]))
        - 10.607456380675*(x[2]*m.log(x[2])))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
