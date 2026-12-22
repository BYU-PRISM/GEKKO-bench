"""ex7_3_1

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  robust stability analysis of a control system
Type:         NLP, minimize
Solver size:  11 variables (0 integer), 7 equations, 7 slacks
Model:        4 variables, 7 constraints (0 equalities), 14 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints
Reference:    0.341739540825, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex7_3_1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(4)]
    m.Equation(10*(x[1]**2*x[2]**3) - 200*x[0] + 10*(x[1]**3*x[2]**2) + 200*(x[1]**2*x[2]**2) + 100*(x[1]**3*x[2])
        + 100*(x[1]*x[2]**3) + x[0]*x[1]*x[2]**2 + x[0]*x[1]**2*x[2] + 1000*(x[1]*x[2]**2)
        + 8*(x[0]*x[2]**2) + 1000*(x[1]**2*x[2]) + 8*(x[0]*x[1]**2) + 6*(x[0]*x[1]*x[2]) - x[0]**2
        + 60*(x[0]*x[2]) + 60*(x[0]*x[1]) <= 0)
    m.Equation(-x[0] - 800*x[3] <= -800)
    m.Equation(x[0] - 800*x[3] <= 800)
    m.Equation(-x[1] - 2*x[3] <= -4)
    m.Equation(x[1] - 2*x[3] <= 4)
    m.Equation(-x[2] - 3*x[3] <= -6)
    m.Equation(x[2] - 3*x[3] <= 6)
    m.Minimize(x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
