"""argauss

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  More''s gaussian problem in 3 variables
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 15 equations, 0 slacks
Model:        3 variables, 15 constraints (15 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; no objective (feasibility); nonlinear
              constraints; functions: exp
Checked:      model equals the source; not solved in the time limit
Source:       argauss.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.4))
    x.append(m.Var(1))
    x.append(m.Var(0))
    m.Equation(x[0]*m.exp(-(0.5*(x[1]*(3.5 - x[2])**2))) == 0.0009)
    m.Equation(x[0]*m.exp(-(0.5*(x[1]*(3 - x[2])**2))) == 0.0044)
    m.Equation(x[0]*m.exp(-(0.5*(x[1]*(2.5 - x[2])**2))) == 0.0175)
    m.Equation(x[0]*m.exp(-(0.5*(x[1]*(2 - x[2])**2))) == 0.054)
    m.Equation(x[0]*m.exp(-(0.5*(x[1]*(1.5 - x[2])**2))) == 0.1295)
    m.Equation(x[0]*m.exp(-(0.5*(x[1]*(1 - x[2])**2))) == 0.242)
    m.Equation(x[0]*m.exp(-(0.5*(x[1]*(0.5 - x[2])**2))) == 0.3521)
    m.Equation(x[0]*m.exp(-(0.5*(x[1]*(-x[2])**2))) == 0.3989)
    m.Equation(x[0]*m.exp(-(0.5*(x[1]*(-x[2] - 0.5)**2))) == 0.3521)
    m.Equation(x[0]*m.exp(-(0.5*(x[1]*(-x[2] - 1)**2))) == 0.242)
    m.Equation(x[0]*m.exp(-(0.5*(x[1]*(-x[2] - 1.5)**2))) == 0.1295)
    m.Equation(x[0]*m.exp(-(0.5*(x[1]*(-x[2] - 2)**2))) == 0.054)
    m.Equation(x[0]*m.exp(-(0.5*(x[1]*(-x[2] - 2.5)**2))) == 0.0175)
    m.Equation(x[0]*m.exp(-(0.5*(x[1]*(-x[2] - 3)**2))) == 0.0044)
    m.Equation(x[0]*m.exp(-(0.5*(x[1]*(-x[2] - 3.5)**2))) == 0.0009)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
