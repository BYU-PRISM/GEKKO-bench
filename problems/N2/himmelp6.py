"""himmelp6

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear problem with inequality constraints, attributed to Himmelblau by B.N. Pshenichnyj
              (case V)
Type:         NLP, minimize
Solver size:  7 variables (0 integer), 5 equations, 5 slacks
Model:        2 variables, 5 constraints (0 equalities), 9 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; quadratic constraints; functions: exp
              division
Reference:    -59.0131249792, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       himmelp6.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(80, lb=0, ub=75))
    x.append(m.Var(100, lb=0, ub=65))
    m.Equation(x[0]*x[1] >= 700)
    m.Equation(0.008*x[0]**2 - x[1] <= 0)
    m.Equation(5*x[0] + 100*x[1] - x[1]**2 <= 2775)
    m.Equation(x[0] - 1.5*x[1] <= 22.5)
    m.Equation(0.16*x[1] - x[0] <= 41.4)
    m.Minimize(3.8112755343*x[0] + 6.8306567613*x[1] - 0.1269366345*x[0]**2 + 0.0020567665*x[0]**3
        - 1.0345e-05*x[0]**4
        - x[1]*(0.0302344793*x[0] - 0.0012813448*x[0]**2 + 3.52599e-05*x[0]**3 - 2.266e-07*x[0]**4)
        - 0.2564581253*x[1]**2 + 0.003460403*x[1]**3 - 1.35139e-05*x[1]**4 - (-(28.1064434908/(x[1] + 1)))
        - (0.0003405462*x[0] - 5.2375e-06*x[0]**2 - 6.3e-09*x[0]**3)*x[1]**2
        - (7e-10*x[0]**3 - 1.6638e-06*x[0])*x[1]**3 + 2.8673112392*m.exp(0.0005*(x[0]*x[1])) - 75.1963666677)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
