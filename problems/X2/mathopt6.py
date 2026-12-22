"""mathopt6

Set:          X2, MINLPLib
Application:  Test Problem
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: exp trigonometric
Reference:    -3.306867818, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       mathopt6.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-0.655668942, lb=-3, ub=3))
    x.append(m.Var(0.346914252, lb=-3, ub=3))
    m.Minimize(m.exp(m.sin(50*x[0])) + m.sin(60*m.exp(x[1])) + m.sin(70*m.sin(x[0])) + m.sin(m.sin(80*x[1]))
        - m.sin(10*x[0] + 10*x[1]) + 0.25*(x[0]**2 + x[1]**2))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
