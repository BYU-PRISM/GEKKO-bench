"""ex6_1_4

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  phase and chemical equilibrium, Gibbs energy minimization
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 4 equations, 0 slacks
Model:        6 variables, 4 constraints (4 equalities), 6 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; quadratic constraints; functions: log
Reference:    -0.294546675937, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex6_1_4.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(7e-05, lb=1e-06, ub=1))
    x.append(m.Var(0.99686, lb=1e-06, ub=1))
    x.append(m.Var(0.00307, lb=1e-06, ub=1))
    x.append(m.Var(0.000474076675116379, lb=0))
    x.append(m.Var(0.997993046160137, lb=0))
    x.append(m.Var(0.0126755759820888, lb=0))
    m.Equation(x[3]*(x[0] + 0.145002897355373*x[1] + 0.989528214945409*x[2]) - x[0] == 0)
    m.Equation(x[4]*(0.293701311601799*x[0] + x[1] + 0.646291923054068*x[2]) - x[1] == 0)
    m.Equation(x[5]*(0.619143628558899*x[0] + 0.239837817616513*x[1] + x[2]) - x[2] == 0)
    m.Equation(x[0] + x[1] + x[2] == 1)
    m.Minimize(x[0]*(m.log(x[0]) + 0.28809) + x[1]*(m.log(x[1]) - 0.29158) + x[2]*(m.log(x[2]) + 0.59336)
        + x[0]*(1.44805026165593*x[4] + 0.989428667054834*x[5])
        + x[1]*(1.12676386427658*x[3] + 1.00363012835441*x[5])
        + x[2]*(0.0347225450624344*x[3] + 0.82681418300153*x[4]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
