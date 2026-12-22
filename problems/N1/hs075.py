"""hs075

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 75 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 4 equations, 0 slacks
Model:        4 variables, 4 constraints (4 equalities), 6 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; nonlinear constraints; functions:
              trigonometric; two-sided rows
Reference:    5174.41266758, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs075.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=-0.48, ub=0.48) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1200) for _ in range(2)]
    m.Equation(x[2] - 1000*m.sin(-x[0] - 0.25) - 1000*m.sin(-x[1] - 0.25) == 894.8)
    m.Equation(x[3] - 1000*m.sin(x[0] - 0.25) - 1000*m.sin(x[0] - x[1] - 0.25) == 894.8)
    m.Equation(1000*m.sin(x[1] - 0.25) + 1000*m.sin(x[1] - x[0] - 0.25) == -1294.8)
    r0 = m.Var(0, lb=-0.48, ub=0.48)
    m.Equation(r0 == x[1] - x[0])
    m.Minimize(3*x[2] + 2*x[3] + 1e-06*x[2]**3 + 6.666666666666666e-07*x[3]**3)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
