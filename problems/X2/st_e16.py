"""st_e16

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  12 variables (0 integer), 9 equations, 0 slacks
Model:        12 variables, 9 constraints (9 equalities), 16 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints; functions: division powers
Reference:    12292.46728, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_e16.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(100, lb=100, ub=290))
    x.append(m.Var(100, lb=100, ub=310))
    x.append(m.Var(100, lb=100, ub=290))
    x.append(m.Var(100, lb=100, ub=330))
    x += [m.Var(0, lb=0, ub=10) for _ in range(8)]
    m.Equation(100*x[8] + x[3]*x[7] - x[0]*x[4] == 0)
    m.Equation(100*x[9] + x[1]*x[6] - x[2]*x[5] == 0)
    m.Equation(x[4]*(x[1] - x[0]) == 800)
    m.Equation(x[5]*(x[3] - x[2]) == 1000)
    m.Equation(x[8] + x[9] == 10)
    m.Equation(x[7] - x[4] + x[8] == 0)
    m.Equation(x[6] - x[5] + x[9] == 0)
    m.Equation(x[6] - x[4] + x[10] == 0)
    m.Equation(x[7] - x[5] + x[11] == 0)
    m.Minimize(1200*(800/(2.5*(0.666666666666667*((320 - x[1])*(300 - x[0]))**0.5 - 0.166666666666667*x[0] - 0.166666666666667*x[1]) + 258.333333333333))**0.6
        + 1200*(5000/(0.666666666666667*((340 - x[3])*(300 - x[2]))**0.5 - 0.166666666666667*x[2] - 0.166666666666667*x[3] + 106.666666666667))**0.6)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
