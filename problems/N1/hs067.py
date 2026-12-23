"""hs067

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 67 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  24 variables (0 integer), 21 equations, 14 slacks
Model:        10 variables, 21 constraints (7 equalities), 31 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; nonlinear constraints; functions: division
Reference:    -1162.02698959, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       hs067.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(3048.2897017272794))
    x.append(m.Var(1745, lb=1e-05, ub=2000))
    x.append(m.Var(12000, lb=1e-05, ub=16000))
    x.append(m.Var(110, lb=1e-05, ub=120))
    x.append(m.Var(1973.9131654646967))
    x.append(m.Var(8.007973160724754))
    x.append(m.Var(3.560779555148116))
    x.append(m.Var(92.77060126854636))
    x.append(m.Var(89.19832477429978))
    x.append(m.Var(145.3118038056391))
    m.Equation(x[5] - (x[2] + x[4])/x[1] == 0)
    m.Equation(x[0] - 0.01*(x[1]*(13.167*x[5] - 0.6667*x[5]**2 + 112)) == 0)
    m.Equation(x[7] - 1.098*x[5] - 0.325*x[8] + 0.038*x[5]**2 == 57.425)
    m.Equation(x[8] - 98000*x[3]/(x[0]*x[6] + 1000*x[3]) == 0)
    m.Equation(x[0] >= 0)
    m.Equation(x[4] >= 0)
    m.Equation(x[8] >= 85)
    m.Equation(x[7] >= 90)
    m.Equation(x[5] >= 3)
    m.Equation(x[6] >= 0.01)
    m.Equation(x[9] >= 145)
    m.Equation(x[0] <= 5000)
    m.Equation(x[4] <= 2000)
    m.Equation(x[8] <= 93)
    m.Equation(x[7] <= 95)
    m.Equation(x[5] <= 12)
    m.Equation(x[6] <= 4)
    m.Equation(x[9] <= 162)
    m.Equation(x[1] - 1.22*x[0] + x[4] == 0)
    m.Equation(x[9] - 3*x[7] == -133)
    m.Equation(x[6] + 0.222*x[9] == 35.82)
    m.Minimize(5.04*x[1] + 0.035*x[2] + 10*x[3] + 3.36*x[4] - 0.063*(x[0]*x[7]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
