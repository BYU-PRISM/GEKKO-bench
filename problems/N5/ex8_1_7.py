"""ex8_1_7

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  small nonconvex NLP
Type:         NLP, minimize
Solver size:  9 variables (0 integer), 5 equations, 4 slacks
Model:        5 variables, 5 constraints (1 equalities), 6 linear or quadratic nonzeros
Features:     convexity not established; quadratic constraints; nonlinear constraints
Reference:    0.0293102760739, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex8_1_7.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=-5, ub=5) for _ in range(5)]
    m.Equation(x[0] + x[1]**2 + x[2]**3 <= 6.24264068711929)
    m.Equation(-x[0] - x[1]**2 - x[2]**3 <= -6.24264068711929)
    m.Equation(x[1] + x[4] - x[2]**2 <= 0.82842712474619)
    m.Equation(x[2]**2 - x[1] - x[4] <= -0.82842712474619)
    m.Equation(0.5*(x[0]*x[3]) + 0.5*(x[0]*x[3]) == 2)
    m.Minimize((x[0] - 1)**2 + (x[0] - x[1])**2 + (x[1] - x[2])**3 + (x[2] - x[4])**4 + (x[4] - x[3])**4)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
