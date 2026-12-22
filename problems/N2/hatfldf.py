"""hatfldf

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  test problem from the OPTIMA user manual
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 3 equations, 0 slacks
Model:        3 variables, 3 constraints (3 equalities), 3 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; no objective (feasibility); nonlinear
              constraints; functions: exp
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hatfldf.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.1) for _ in range(3)]
    m.Equation(x[2] + x[0]*m.exp(x[1]) == 0.032)
    m.Equation(x[2] + x[0]*m.exp(2*x[1]) == 0.056)
    m.Equation(x[2] + x[0]*m.exp(3*x[1]) == 0.099)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
