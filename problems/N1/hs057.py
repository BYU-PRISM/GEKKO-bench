"""hs057

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 57 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 3 equations, 3 slacks
Model:        2 variables, 3 constraints (0 equalities), 3 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; quadratic constraints; functions: exp
Reference:    0.0284595939968, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs057.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.42))
    x.append(m.Var(5))
    m.Equation(0.49*x[1] - x[0]*x[1] >= 0.09)
    m.Equation(x[0] >= 0.4)
    m.Equation(x[1] >= -4)
    m.Minimize((x[0] - x[0])**2 + (x[0] - x[0])**2 + (0.48 - x[0] - (0.49 - x[0])*m.exp(-(2*x[1])))**2
        + (0.47 - x[0] - (0.49 - x[0])*m.exp(-(2*x[1])))**2
        + (0.48 - x[0] - (0.49 - x[0])*m.exp(-(2*x[1])))**2
        + (0.47 - x[0] - (0.49 - x[0])*m.exp(-(2*x[1])))**2
        + (0.46 - x[0] - (0.49 - x[0])*m.exp(-(4*x[1])))**2
        + (0.46 - x[0] - (0.49 - x[0])*m.exp(-(4*x[1])))**2
        + (0.45 - x[0] - (0.49 - x[0])*m.exp(-(4*x[1])))**2
        + (0.43 - x[0] - (0.49 - x[0])*m.exp(-(4*x[1])))**2
        + (0.45 - x[0] - (0.49 - x[0])*m.exp(-(6*x[1])))**2
        + (0.43 - x[0] - (0.49 - x[0])*m.exp(-(6*x[1])))**2
        + (0.43 - x[0] - (0.49 - x[0])*m.exp(-(6*x[1])))**2
        + (0.44 - x[0] - (0.49 - x[0])*m.exp(-(8*x[1])))**2
        + (0.43 - x[0] - (0.49 - x[0])*m.exp(-(8*x[1])))**2
        + (0.43 - x[0] - (0.49 - x[0])*m.exp(-(8*x[1])))**2
        + (0.46 - x[0] - (0.49 - x[0])*m.exp(-(10*x[1])))**2
        + (0.45 - x[0] - (0.49 - x[0])*m.exp(-(10*x[1])))**2
        + (0.42 - x[0] - (0.49 - x[0])*m.exp(-(12*x[1])))**2
        + (0.42 - x[0] - (0.49 - x[0])*m.exp(-(12*x[1])))**2
        + (0.43 - x[0] - (0.49 - x[0])*m.exp(-(12*x[1])))**2
        + (0.41 - x[0] - (0.49 - x[0])*m.exp(-(14*x[1])))**2
        + (0.41 - x[0] - (0.49 - x[0])*m.exp(-(14*x[1])))**2
        + (0.4 - x[0] - (0.49 - x[0])*m.exp(-(14*x[1])))**2
        + (0.42 - x[0] - (0.49 - x[0])*m.exp(-(16*x[1])))**2
        + (0.4 - x[0] - (0.49 - x[0])*m.exp(-(16*x[1])))**2
        + (0.4 - x[0] - (0.49 - x[0])*m.exp(-(16*x[1])))**2
        + (0.41 - x[0] - (0.49 - x[0])*m.exp(-(18*x[1])))**2
        + (0.4 - x[0] - (0.49 - x[0])*m.exp(-(18*x[1])))**2
        + (0.41 - x[0] - (0.49 - x[0])*m.exp(-(18*x[1])))**2
        + (0.41 - x[0] - (0.49 - x[0])*m.exp(-(20*x[1])))**2
        + (0.4 - x[0] - (0.49 - x[0])*m.exp(-(20*x[1])))**2
        + (0.4 - x[0] - (0.49 - x[0])*m.exp(-(22*x[1])))**2
        + (0.4 - x[0] - (0.49 - x[0])*m.exp(-(22*x[1])))**2
        + (0.38 - x[0] - (0.49 - x[0])*m.exp(-(22*x[1])))**2
        + (0.41 - x[0] - (0.49 - x[0])*m.exp(-(24*x[1])))**2
        + (0.4 - x[0] - (0.49 - x[0])*m.exp(-(24*x[1])))**2
        + (0.4 - x[0] - (0.49 - x[0])*m.exp(-(26*x[1])))**2
        + (0.41 - x[0] - (0.49 - x[0])*m.exp(-(28*x[1])))**2
        + (0.38 - x[0] - (0.49 - x[0])*m.exp(-(28*x[1])))**2
        + (0.4 - x[0] - (0.49 - x[0])*m.exp(-(30*x[1])))**2
        + (0.4 - x[0] - (0.49 - x[0])*m.exp(-(30*x[1])))**2
        + (0.39 - x[0] - (0.49 - x[0])*m.exp(-(32*x[1])))**2
        + (0.39 - x[0] - (0.49 - x[0])*m.exp(-(34*x[1])))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
