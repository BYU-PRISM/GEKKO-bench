"""ex6_1_3

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  phase and chemical equilibrium, Gibbs energy minimization
Type:         NLP, minimize
Solver size:  12 variables (0 integer), 9 equations, 0 slacks
Model:        12 variables, 9 constraints (9 equalities), 12 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; quadratic constraints; functions: log
Reference:    -0.352497811192, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex6_1_3.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.29949, lb=1e-07, ub=0.2995))
    x.append(m.Var(1e-05, lb=1e-07, ub=0.2995))
    x.append(m.Var(0.06551, lb=1e-07, ub=0.1998))
    x.append(m.Var(0.13429, lb=1e-07, ub=0.1998))
    x.append(m.Var(0.49873, lb=1e-07, ub=0.4994))
    x.append(m.Var(0.00067, lb=1e-07, ub=0.4994))
    x.append(m.Var(0.373197867737302, lb=0))
    x.append(m.Var(0.000496390669236887, lb=0))
    x.append(m.Var(0.137685122950498, lb=0))
    x.append(m.Var(0.996764152762375, lb=0))
    x.append(m.Var(0.71260468488485, lb=0))
    x.append(m.Var(0.0203746428730577, lb=0))
    m.Equation(x[6]*(x[0] + 0.145002897355373*x[2] + 0.989528214945409*x[4]) - x[0] == 0)
    m.Equation(x[7]*(x[1] + 0.145002897355373*x[3] + 0.989528214945409*x[5]) - x[1] == 0)
    m.Equation(x[8]*(0.293701311601799*x[0] + x[2] + 0.646291923054068*x[4]) - x[2] == 0)
    m.Equation(x[9]*(0.293701311601799*x[1] + x[3] + 0.646291923054068*x[5]) - x[3] == 0)
    m.Equation(x[10]*(0.619143628558899*x[0] + 0.239837817616513*x[2] + x[4]) - x[4] == 0)
    m.Equation(x[11]*(0.619143628558899*x[1] + 0.239837817616513*x[3] + x[5]) - x[5] == 0)
    m.Equation(x[0] + x[1] == 0.2995)
    m.Equation(x[2] + x[3] == 0.1998)
    m.Equation(x[4] + x[5] == 0.4994)
    m.Minimize(x[0]*(m.log(x[0]) - m.log(x[0] + x[2] + x[4])) + x[2]*(m.log(x[2]) - m.log(x[0] + x[2] + x[4]))
        + x[4]*(m.log(x[4]) - m.log(x[0] + x[2] + x[4])) + x[1]*(m.log(x[1]) - m.log(x[1] + x[3] + x[5]))
        + x[3]*(m.log(x[3]) - m.log(x[1] + x[3] + x[5])) + x[5]*(m.log(x[5]) - m.log(x[1] + x[3] + x[5]))
        + x[0]*(1.44805026165593*x[8] + 0.989428667054834*x[10])
        + x[2]*(1.12676386427658*x[6] + 1.00363012835441*x[10])
        + x[4]*(0.0347225450624344*x[6] + 0.82681418300153*x[8])
        + x[1]*(1.44805026165593*x[9] + 0.989428667054834*x[11])
        + x[3]*(1.12676386427658*x[7] + 1.00363012835441*x[11])
        + x[5]*(0.0347225450624344*x[7] + 0.82681418300153*x[9]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
