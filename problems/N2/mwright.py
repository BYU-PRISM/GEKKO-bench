"""mwright

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  example by Margaret Wright
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 3 equations, 0 slacks
Model:        5 variables, 3 constraints (3 equalities), 3 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; quadratic constraints
Reference:    24.9788095318, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       mwright.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-1))
    x.append(m.Var(2))
    x.append(m.Var(1))
    x += [m.Var(-2) for _ in range(2)]
    m.Equation(x[0] + x[1]**2 + x[2]**2 == 6.242640687119286)
    m.Equation(x[1] + x[4] - x[2]**2 == 0.8284271247461903)
    m.Equation(x[0]*x[3] == 2)
    m.Minimize(x[0]**2 + (x[0] - x[1])**2 + (x[1] - x[2])**3 + (x[2] - x[4])**4 + (x[4] - x[3])**4)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
