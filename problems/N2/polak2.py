"""polak2

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear minmax problem in ten variables
Type:         NLP, minimize
Solver size:  13 variables (0 integer), 2 equations, 2 slacks
Model:        11 variables, 2 constraints (0 equalities), 3 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions: exp
Reference:    54.5981500232, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       polak2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(100))
    x += [m.Var(0.1) for _ in range(9)]
    x.append(m.Var(0))
    m.Equation(m.exp(1e-08*x[0]**2 + (x[1] + 2)**2 + x[2]**2 + 4*x[3]**2 + x[4]**2 + x[5]**2 + x[6]**2 + x[7]**2 + x[8]**2
        + x[9]**2)
        - x[10] <= 0)
    m.Equation(m.exp(1e-08*x[0]**2 + (x[1] - 2)**2 + x[2]**2 + 4*x[3]**2 + x[4]**2 + x[5]**2 + x[6]**2 + x[7]**2 + x[8]**2
        + x[9]**2)
        - x[10] <= 0)
    m.Minimize(x[10])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
