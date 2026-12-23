"""braninu

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  standard test function
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 3 equations, 1 slack
Model:        2 variables, 3 constraints (2 equalities), 4 linear or quadratic nonzeros
Features:     convexity not established; functions: trigonometric; two-sided rows
Reference:    0.397886769013, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       braninu.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(2)]
    r0 = m.Var(0, lb=-5, ub=10)
    m.Equation(r0 == x[0])
    r1 = m.Var(0, lb=0, ub=15)
    m.Equation(r1 == x[1])
    m.Equation(x[0] + x[1] <= 6)
    m.Minimize((x[1] - 5.1*x[0]**2/39.47841760435743 + 5*x[0]/3.141592653589793 - 6)**2
        + 9.602112642270262*m.cos(x[0]) + 10)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
