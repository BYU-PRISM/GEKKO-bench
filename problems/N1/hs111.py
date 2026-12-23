"""hs111

Set:          N1, Hock-Schittkowski
Application:  chemical equilibrium problem involving 3 linear equality constraints
Type:         NLP, minimize
Solver size:  10 variables (0 integer), 3 equations, 0 slacks
Model:        10 variables, 3 constraints (3 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; nonlinear constraints; functions: exp log
Reference:    -47.76109086, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       hs111.nl
Also in:      N5/hs111
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(-2.3, lb=-100, ub=100) for _ in range(10)]
    m.Equation(m.exp(x[0]) + 2*m.exp(x[1]) + 2*m.exp(x[2]) + m.exp(x[5]) + m.exp(x[9]) == 2)
    m.Equation(m.exp(x[3]) + 2*m.exp(x[4]) + m.exp(x[5]) + m.exp(x[6]) == 1)
    m.Equation(m.exp(x[2]) + m.exp(x[6]) + m.exp(x[7]) + 2*m.exp(x[8]) + m.exp(x[9]) == 1)
    m.Minimize(m.exp(x[0])*(x[0]
        - m.log(m.exp(x[0]) + m.exp(x[1]) + m.exp(x[2]) + m.exp(x[3]) + m.exp(x[4]) + m.exp(x[5]) + m.exp(x[6])
        + m.exp(x[7]) + m.exp(x[8]) + m.exp(x[9])) - 6.089)
        + m.exp(x[1])*(x[1]
        - m.log(m.exp(x[0]) + m.exp(x[1]) + m.exp(x[2]) + m.exp(x[3]) + m.exp(x[4]) + m.exp(x[5]) + m.exp(x[6])
        + m.exp(x[7]) + m.exp(x[8]) + m.exp(x[9])) - 17.164)
        + m.exp(x[2])*(x[2]
        - m.log(m.exp(x[0]) + m.exp(x[1]) + m.exp(x[2]) + m.exp(x[3]) + m.exp(x[4]) + m.exp(x[5]) + m.exp(x[6])
        + m.exp(x[7]) + m.exp(x[8]) + m.exp(x[9])) - 34.054)
        + m.exp(x[3])*(x[3]
        - m.log(m.exp(x[0]) + m.exp(x[1]) + m.exp(x[2]) + m.exp(x[3]) + m.exp(x[4]) + m.exp(x[5]) + m.exp(x[6])
        + m.exp(x[7]) + m.exp(x[8]) + m.exp(x[9])) - 5.914)
        + m.exp(x[4])*(x[4]
        - m.log(m.exp(x[0]) + m.exp(x[1]) + m.exp(x[2]) + m.exp(x[3]) + m.exp(x[4]) + m.exp(x[5]) + m.exp(x[6])
        + m.exp(x[7]) + m.exp(x[8]) + m.exp(x[9])) - 24.721)
        + m.exp(x[5])*(x[5]
        - m.log(m.exp(x[0]) + m.exp(x[1]) + m.exp(x[2]) + m.exp(x[3]) + m.exp(x[4]) + m.exp(x[5]) + m.exp(x[6])
        + m.exp(x[7]) + m.exp(x[8]) + m.exp(x[9])) - 14.986)
        + m.exp(x[6])*(x[6]
        - m.log(m.exp(x[0]) + m.exp(x[1]) + m.exp(x[2]) + m.exp(x[3]) + m.exp(x[4]) + m.exp(x[5]) + m.exp(x[6])
        + m.exp(x[7]) + m.exp(x[8]) + m.exp(x[9])) - 24.1)
        + m.exp(x[7])*(x[7]
        - m.log(m.exp(x[0]) + m.exp(x[1]) + m.exp(x[2]) + m.exp(x[3]) + m.exp(x[4]) + m.exp(x[5]) + m.exp(x[6])
        + m.exp(x[7]) + m.exp(x[8]) + m.exp(x[9])) - 10.708)
        + m.exp(x[8])*(x[8]
        - m.log(m.exp(x[0]) + m.exp(x[1]) + m.exp(x[2]) + m.exp(x[3]) + m.exp(x[4]) + m.exp(x[5]) + m.exp(x[6])
        + m.exp(x[7]) + m.exp(x[8]) + m.exp(x[9])) - 26.662)
        + m.exp(x[9])*(x[9]
        - m.log(m.exp(x[0]) + m.exp(x[1]) + m.exp(x[2]) + m.exp(x[3]) + m.exp(x[4]) + m.exp(x[5]) + m.exp(x[6])
        + m.exp(x[7]) + m.exp(x[8]) + m.exp(x[9])) - 22.179))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
