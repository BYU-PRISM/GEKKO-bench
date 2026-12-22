"""hs117

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 117 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  20 variables (0 integer), 5 equations, 5 slacks
Model:        15 variables, 5 constraints (0 equalities), 72 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; quadratic constraints
Reference:    32.3486772035, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs117.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.001, lb=0) for _ in range(11)]
    x.append(m.Var(60, lb=0))
    x += [m.Var(0.001, lb=0) for _ in range(3)]
    m.Equation(60*x[0] - 40*x[1] - 20*x[2] + 64*x[3] - 20*x[4] + 16*x[5] + 3.5*x[7] - 2*x[10] + x[11] + x[12] - x[13]
        - x[14] + 12*x[0]**2 >= 15)
    m.Equation(78*x[1] - 40*x[0] - 12*x[2] - 62*x[3] + 64*x[4] - 2*x[5] + 2*x[6] + 2*x[8] + 9*x[9] + x[11] + 2*x[12]
        - 2*x[13] - x[14] + 24*x[1]**2 >= 27)
    m.Equation(20*x[2] - 20*x[0] - 12*x[1] - 12*x[3] - 20*x[4] - 2*x[7] + 2*x[9] + 4*x[10] + x[11] + 3*x[12] - 3*x[13]
        - x[14] + 30*x[2]**2 >= 36)
    m.Equation(64*x[0] - 62*x[1] - 12*x[2] + 78*x[3] - 40*x[4] - x[5] - 4*x[6] + 4*x[8] - x[9] + x[11] + 2*x[12]
        - 4*x[13] - x[14] + 18*x[3]**2 >= 18)
    m.Equation(64*x[1] - 20*x[0] - 20*x[2] - 40*x[3] + 60*x[4] - 2*x[6] + x[8] + 2.8*x[9] + x[11] + x[12] - 5*x[13]
        - x[14] + 6*x[4]**2 >= 12)
    m.Minimize(40*x[5] + 2*x[6] + 0.25*x[7] + 4*x[8] + 4*x[9] + x[10] + 40*x[11] + 60*x[12] - 5*x[13] - x[14]
        + 30*(x[0]*x[0]) - 20*(x[1]*x[0]) - 10*(x[2]*x[0]) + 32*(x[3]*x[0]) - 10*(x[4]*x[0])
        - 20*(x[0]*x[1]) + 39*(x[1]*x[1]) - 6*(x[2]*x[1]) - 31*(x[3]*x[1]) + 32*(x[4]*x[1])
        - 10*(x[0]*x[2]) - 6*(x[1]*x[2]) + 10*(x[2]*x[2]) - 6*(x[3]*x[2]) - 10*(x[4]*x[2])
        + 32*(x[0]*x[3]) - 31*(x[1]*x[3]) - 6*(x[2]*x[3]) + 39*(x[3]*x[3]) - 20*(x[4]*x[3])
        - 10*(x[0]*x[4]) + 32*(x[1]*x[4]) - 10*(x[2]*x[4]) - 20*(x[3]*x[4]) + 30*(x[4]*x[4]) + 8*x[0]**3
        + 16*x[1]**3 + 20*x[2]**3 + 12*x[3]**3 + 4*x[4]**3)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
