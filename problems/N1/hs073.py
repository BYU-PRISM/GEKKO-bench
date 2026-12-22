"""hs073

Set:          N1, Hock-Schittkowski
Application:  cattle feed blending, no. 73 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 3 equations, 2 slacks
Model:        4 variables, 3 constraints (1 equalities), 16 linear or quadratic nonzeros
Features:     convexity not established; nonlinear constraints; functions: sqrt
Reference:    29.8943780415, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs073.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1, lb=0) for _ in range(4)]
    m.Equation(12*x[0] + 11.9*x[1] + 41.8*x[2] + 52.1*x[3]
        - 1.645*m.sqrt(0.28*x[0]**2 + 0.19*x[1]**2 + 20.5*x[2]**2 + 0.62*x[3]**2) >= 21)
    m.Equation(2.3*x[0] + 5.6*x[1] + 11.1*x[2] + 1.3*x[3] >= 5)
    m.Equation(x[0] + x[1] + x[2] + x[3] == 1)
    m.Minimize(24.55*x[0] + 26.75*x[1] + 39*x[2] + 40.5*x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
