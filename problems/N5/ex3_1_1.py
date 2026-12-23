"""ex3_1_1

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  quadratically constrained NLP (Floudas)
Type:         NLP, minimize
Solver size:  14 variables (0 integer), 6 equations, 6 slacks
Model:        8 variables, 6 constraints (0 equalities), 15 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; quadratic constraints; wide coefficient range (1e+06)
Reference:    7049.2480088, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex3_1_1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(579.19, lb=100, ub=10000))
    x.append(m.Var(1360.13, lb=1000, ub=10000))
    x.append(m.Var(5109.92, lb=1000, ub=10000))
    x.append(m.Var(182.01, lb=10, ub=1000))
    x.append(m.Var(295.6, lb=10, ub=1000))
    x.append(m.Var(217.99, lb=10, ub=1000))
    x.append(m.Var(286.4, lb=10, ub=1000))
    x.append(m.Var(395.6, lb=10, ub=1000))
    m.Equation(100*x[0] + 833.33252*x[3] - x[0]*x[5] <= 83333.333)
    m.Equation(1250*x[4] - 1250*x[3] + x[1]*x[3] - x[1]*x[6] <= 0)
    m.Equation(x[2]*x[4] - 2500*x[4] - x[2]*x[7] <= -1250000)
    m.Equation(0.0025*x[3] + 0.0025*x[5] <= 1)
    m.Equation(0.0025*x[4] - 0.0025*x[3] + 0.0025*x[6] <= 1)
    m.Equation(0.01*x[7] - 0.01*x[4] <= 1)
    m.Minimize(x[0] + x[1] + x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
