"""st_e37

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 1 equation, 1 slack
Model:        2 variables, 1 constraint (0 equalities), 2 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; functions: exp; fixed variables
Reference:    0.00104172024, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_e37.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=100) for _ in range(2)]
    x += [m.Param(1) for _ in range(2)]
    m.Equation(x[0] - x[1] <= 0)
    m.Minimize((x[2] + x[3] - 1.9837)**2 + (m.exp(-x[0])*x[2] + m.exp(-x[1])*x[3] - 0.8393)**2
        + (m.exp(-(2*x[0]))*x[2] + m.exp(-(2*x[1]))*x[3] - 0.4305)**2
        + (m.exp(-(3*x[0]))*x[2] + m.exp(-(3*x[1]))*x[3] - 0.2441)**2
        + (m.exp(-(4*x[0]))*x[2] + m.exp(-(4*x[1]))*x[3] - 0.1248)**2
        + (m.exp(-(5*x[0]))*x[2] + m.exp(-(5*x[1]))*x[3] - 0.0981)**2
        + (m.exp(-(6*x[0]))*x[2] + m.exp(-(6*x[1]))*x[3] - 0.0549)**2
        + (m.exp(-(7*x[0]))*x[2] + m.exp(-(7*x[1]))*x[3] - 0.0174)**2
        + (m.exp(-(8*x[0]))*x[2] + m.exp(-(8*x[1]))*x[3] - 0.0249)**2
        + (m.exp(-(9*x[0]))*x[2] + m.exp(-(9*x[1]))*x[3] - 0.0154)**2
        + (m.exp(-(10*x[0]))*x[2] + m.exp(-(10*x[1]))*x[3] - 0.0127)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
