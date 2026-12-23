"""congigmz

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  constrained nonlinear minmax problem. This problem is a constrained variant of problem G1GOMEZ1:
              the linear constraints C4 and C5 have been added
Type:         NLP, minimize
Solver size:  8 variables (0 integer), 5 equations, 5 slacks
Model:        3 variables, 5 constraints (0 equalities), 11 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; quadratic constraints
Reference:    27.99999919, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       congigmz.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(2) for _ in range(3)]
    m.Equation(x[2] - 4*x[1] - x[1]**2 - x[0]**2 >= 0)
    m.Equation(2*x[0]**2 - x[1]**2 <= -4)
    m.Equation(5*x[0] - x[1] + x[2] >= 0)
    m.Equation(x[2] - 5*x[0] - x[1] >= 0)
    m.Equation(x[0] + x[1] <= -10)
    m.Minimize(x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
