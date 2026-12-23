"""hs099

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 99 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  23 variables (0 integer), 18 equations, 0 slacks
Model:        23 variables, 18 constraints (18 equalities), 39 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; nonlinear constraints; functions:
              trigonometric
Reference:    -831079891.51, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       hs099.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.5, lb=0, ub=1.58) for _ in range(7)]
    x += [m.Var(0) for _ in range(16)]
    m.Equation(x[8] - x[7] - 25*x[15] - 15625*m.sin(x[0]) == -10000)
    m.Equation(x[9] - x[8] - 25*x[16] - 15625*m.sin(x[1]) == -10000)
    m.Equation(x[10] - x[9] - 50*x[17] - 93750*m.sin(x[2]) == -40000)
    m.Equation(x[11] - x[10] - 50*x[18] - 93750*m.sin(x[3]) == -40000)
    m.Equation(x[12] - x[11] - 50*x[19] - 93750*m.sin(x[4]) == -40000)
    m.Equation(x[13] - x[12] - 90*x[20] - 405000*m.sin(x[5]) == -129600)
    m.Equation(x[14] - x[13] - 90*x[21] - 405000*m.sin(x[6]) == -129600)
    m.Equation(x[16] - x[15] - 1250*m.sin(x[0]) == -800)
    m.Equation(x[17] - x[16] - 1250*m.sin(x[1]) == -800)
    m.Equation(x[18] - x[17] - 3750*m.sin(x[2]) == -1600)
    m.Equation(x[19] - x[18] - 3750*m.sin(x[3]) == -1600)
    m.Equation(x[20] - x[19] - 3750*m.sin(x[4]) == -1600)
    m.Equation(x[21] - x[20] - 9000*m.sin(x[5]) == -2880)
    m.Equation(x[22] - x[21] - 9000*m.sin(x[6]) == -2880)
    m.Equation(x[14] == 100000)
    m.Equation(x[22] == 1000)
    m.Equation(x[7] == 0)
    m.Equation(x[15] == 0)
    m.Minimize(-(1250*m.cos(x[0]) + 1250*m.cos(x[1]) + 3750*m.cos(x[2]) + 3750*m.cos(x[3]) + 3750*m.cos(x[4])
        + 9000*m.cos(x[5]) + 9000*m.cos(x[6]))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
