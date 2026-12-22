"""hs086

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 86 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  15 variables (0 integer), 10 equations, 10 slacks
Model:        5 variables, 10 constraints (0 equalities), 42 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only
Reference:    -32.3486793889, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs086.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(4)]
    x.append(m.Var(1, lb=0))
    m.Equation(2*x[1] - 16*x[0] + x[3] >= -40)
    m.Equation(4*x[3] - 2*x[1] + 2*x[4] >= -2)
    m.Equation(2*x[2] - 3.5*x[0] >= -0.25)
    m.Equation(-(2*x[1]) - 4*x[3] - x[4] >= -4)
    m.Equation(x[3] - 9*x[1] - 2*x[2] - 2.8*x[4] >= -4)
    m.Equation(2*x[0] - 4*x[2] >= -1)
    m.Equation(-x[0] - x[1] - x[2] - x[3] - x[4] >= -40)
    m.Equation(-x[0] - 2*x[1] - 3*x[2] - 2*x[3] - x[4] >= -60)
    m.Equation(x[0] + 2*x[1] + 3*x[2] + 4*x[3] + 5*x[4] >= 5)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] >= 1)
    m.Minimize(30*(x[0]*x[0]) - 15*x[0] - 27*x[1] - 36*x[2] - 18*x[3] - 12*x[4] - 20*(x[0]*x[1]) - 10*(x[0]*x[2])
        + 32*(x[0]*x[3]) - 10*(x[0]*x[4]) - 20*(x[1]*x[0]) + 39*(x[1]*x[1]) - 6*(x[1]*x[2])
        - 31*(x[1]*x[3]) + 32*(x[1]*x[4]) - 10*(x[2]*x[0]) - 6*(x[2]*x[1]) + 10*(x[2]*x[2])
        - 6*(x[2]*x[3]) - 10*(x[2]*x[4]) + 32*(x[3]*x[0]) - 31*(x[3]*x[1]) - 6*(x[3]*x[2])
        + 39*(x[3]*x[3]) - 20*(x[3]*x[4]) - 10*(x[4]*x[0]) + 32*(x[4]*x[1]) - 10*(x[4]*x[2])
        - 20*(x[4]*x[3]) + 30*(x[4]*x[4]) + 4*x[0]**3 + 8*x[1]**3 + 10*x[2]**3 + 6*x[3]**3 + 2*x[4]**3)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
