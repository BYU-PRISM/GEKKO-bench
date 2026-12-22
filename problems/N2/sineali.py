"""sineali

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  variation on the extended Rosenbrock function in which the squares are replaced by sines. Bounds
              are imposed on the variables to avoid multiple minima
Type:         NLP, minimize
Solver size:  20 variables (0 integer), 0 equations, 0 slacks
Model:        20 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    -1900.99875093, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       sineali.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=-4.71238898025, ub=1.57079632675))
    x += [m.Var(0, lb=-4.510731456119814, ub=1.772453850880186) for _ in range(19)]
    m.Minimize(m.sin(x[0] - 1) + 100*m.sin(x[1] - x[0]**2) + 100*m.sin(x[2] - x[1]**2) + 100*m.sin(x[3] - x[2]**2)
        + 100*m.sin(x[4] - x[3]**2) + 100*m.sin(x[5] - x[4]**2) + 100*m.sin(x[6] - x[5]**2)
        + 100*m.sin(x[7] - x[6]**2) + 100*m.sin(x[8] - x[7]**2) + 100*m.sin(x[9] - x[8]**2)
        + 100*m.sin(x[10] - x[9]**2) + 100*m.sin(x[11] - x[10]**2) + 100*m.sin(x[12] - x[11]**2)
        + 100*m.sin(x[13] - x[12]**2) + 100*m.sin(x[14] - x[13]**2) + 100*m.sin(x[15] - x[14]**2)
        + 100*m.sin(x[16] - x[15]**2) + 100*m.sin(x[17] - x[16]**2) + 100*m.sin(x[18] - x[17]**2)
        + 100*m.sin(x[19] - x[18]**2))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
