"""ex7_3_5

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  robust stability analysis of a control system
Type:         NLP, minimize
Solver size:  17 variables (0 integer), 15 equations, 4 slacks
Model:        13 variables, 15 constraints (11 equalities), 23 linear or quadratic nonzeros
Features:     convexity not established; quadratic constraints; nonlinear constraints
Reference:    1.20689648277, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex7_3_5.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=10))
    x += [m.Var(0) for _ in range(10)]
    m.Equation(x[11] + x[9]*x[2]**8 - x[7]*x[2]**6 + x[5]*x[2]**4 - x[3]*x[2]**2 == 0)
    m.Equation(x[8]*x[2]**6 - x[12] - x[6]*x[2]**4 + x[4]*x[2]**2 == 0)
    m.Equation(x[11] - 4.53*x[0]**2 == 0)
    m.Equation(x[12] - 0.364*x[0] - 5.28*x[0]**2 == 0)
    m.Equation(x[3] - 0.425*x[0] - 1.13*x[0]**2 - 5.72*(x[0]**2*x[1]) == 0)
    m.Equation(x[4] - 0.0911*x[0] - 6.93*(x[0]**2*x[1]) == 0.00422)
    m.Equation(x[5] - 0.168*(x[0]*x[1]) - 1.45*(x[0]**2*x[1]) == 0.000338)
    m.Equation(x[6] - 1.56*(x[0]**2*x[1]**2) - 0.00084*(x[0]**2*x[1]) - 0.0135*(x[0]*x[1]) == 1.35e-05)
    m.Equation(x[7] - 0.125*(x[0]**2*x[1]**2) - 1.68e-05*(x[0]**2*x[1]) - 0.000539*(x[0]*x[1]) == 2.7e-07)
    m.Equation(x[8] - 1.08e-05*(x[0]*x[1]) - 0.005*(x[0]**2*x[1]**2) == 0)
    m.Equation(x[9] - 0.0001*(x[0]**2*x[1]**2) == 0)
    m.Equation(-x[0] - 0.145*x[10] <= -0.175)
    m.Equation(x[0] - 0.145*x[10] <= 0.175)
    m.Equation(-x[1] - 0.15*x[10] <= -0.2)
    m.Equation(x[1] - 0.15*x[10] <= 0.2)
    m.Minimize(x[10])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
