"""hs062

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 62 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 1 equation, 0 slacks
Model:        3 variables, 1 constraint (1 equalities), 3 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: log division
Reference:    -26272.5144873, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs062.nl
Also in:      N5/hs62
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.7, lb=0, ub=1))
    x.append(m.Var(0.2, lb=0, ub=1))
    x.append(m.Var(0.1, lb=0, ub=1))
    m.Equation(x[0] + x[1] + x[2] == 1)
    m.Minimize(-(8204.369999999999*m.log((x[0] + x[1] + x[2] + 0.03)/(0.09*x[0] + x[1] + x[2] + 0.03)))
        - 9008.72*m.log((x[1] + x[2] + 0.03)/(0.07*x[1] + x[2] + 0.03))
        - 9330.46*m.log((x[2] + 0.03)/(0.13*x[2] + 0.03)))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
