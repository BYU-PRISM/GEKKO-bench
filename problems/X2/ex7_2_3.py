"""ex7_2_3

Set:          X2, MINLPLib
Application:  generalized geometric programming
Type:         NLP, minimize
Solver size:  14 variables (0 integer), 6 equations, 6 slacks
Model:        8 variables, 6 constraints (0 equalities), 10 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; nonlinear constraints; functions: division
Reference:    7049.24802, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex7_2_3.nl
Also in:      N5/ex7_2_3
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(100, lb=100, ub=10000))
    x += [m.Var(1000, lb=1000, ub=10000) for _ in range(2)]
    x += [m.Var(10, lb=10, ub=1000) for _ in range(5)]
    m.Equation(833.33252*x[3]/x[0]/x[5] + 100/x[5] - 83333.333/(x[0]*x[5]) <= 1)
    m.Equation(1250*x[4]/x[1]/x[6] + x[3]/x[6] - 1250*x[3]/x[1]/x[6] <= 1)
    m.Equation(1250000/(x[2]*x[7]) + x[4]/x[7] - 2500*x[4]/x[2]/x[7] <= 1)
    m.Equation(0.0025*x[3] + 0.0025*x[5] <= 1)
    m.Equation(0.0025*x[4] - 0.0025*x[3] + 0.0025*x[6] <= 1)
    m.Equation(0.01*x[7] - 0.01*x[4] <= 1)
    m.Minimize(x[0] + x[1] + x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
