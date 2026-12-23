"""hs087

Set:          N1, Hock-Schittkowski
Application:  nonlinear electrical network, no. 87 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  9 variables (0 integer), 4 equations, 0 slacks
Model:        9 variables, 4 constraints (4 equalities), 11 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; nonlinear constraints; functions:
              trigonometric
Reference:    8827.5977335, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs087.nl
Also in:      N5/hs87
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(419.5, lb=340, ub=420))
    x.append(m.Var(340.5, lb=340, ub=420))
    x.append(m.Var(0.5, lb=0, ub=0.5236))
    x.append(m.Var(198.175, lb=-1000, ub=1000))
    x.append(m.Var(0, lb=0, ub=300))
    x += [m.Var(0, lb=0, ub=100) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=800))
    m.Equation(x[4] + x[5] + 0.007629045301270999*(x[0]*x[1]*m.cos(1.48477 - x[2])) - 0.0006565005618922932*x[0]**2 == 300)
    m.Equation(x[6] + x[7] + x[8] + 0.007629045301270999*(x[0]*x[1]*m.cos(x[2] + 1.48477))
        - 0.0006565005618922932*x[1]**2 == 0)
    m.Equation(x[3] + 0.007629045301270999*(x[0]*x[1]*m.sin(x[2] + 1.48477)) - 0.006895840829735231*x[1]**2 == 0)
    m.Equation(0.006895840829735231*x[0]**2 - 0.007629045301270999*(x[0]*x[1]*m.sin(1.48477 - x[2])) == -200)
    m.Minimize(30*x[4] + 31*x[5] + 28*x[6] + 29*x[7] + 30*x[8])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
