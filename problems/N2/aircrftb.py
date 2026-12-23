"""aircrftb

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  The aircraft stability problem by Rheinboldt, as a function of the elevator, aileron and rudder
              deflection controls
Type:         NLP, minimize
Solver size:  8 variables (0 integer), 3 equations, 0 slacks
Model:        8 variables, 3 constraints (3 equalities), 23 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only
Reference:    -2.30244873179e-07, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       aircrftb.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(5)]
    x.append(m.Var(-0.05))
    x.append(m.Var(0.1))
    x.append(m.Var(0))
    d0 = m.Intermediate(0.107*x[1] - 3.933*x[0] + 0.126*x[2] - 9.99*x[4] - 45.83*x[6] - 7.64*x[7])
    d1 = m.Intermediate(-(0.987*x[1]) - 22.95*x[3] - 28.37*x[5])
    d2 = m.Intermediate(0.002*x[0] - 0.235*x[2] + 5.67*x[4] - 0.921*x[6] - 6.51*x[7])
    d3 = m.Intermediate(x[1] - x[3] - 0.168*x[5])
    d4 = m.Intermediate(-x[2] - 0.196*x[4] - 0.0071*x[6])
    d5 = m.Intermediate(8.39*(x[2]*x[3]) - 0.727*(x[1]*x[2]) - 684.4*(x[3]*x[4]) + 63.5*(x[3]*x[1]))
    d6 = m.Intermediate(0.949*(x[0]*x[2]) + 0.173*(x[0]*x[4]))
    d7 = m.Intermediate(1.132*(x[3]*x[1]) - 0.716*(x[0]*x[1]) - 1.578*(x[0]*x[3]))
    d8 = m.Intermediate(-(x[0]*x[4]))
    d9 = m.Intermediate(x[0]*x[3])
    m.Equation(x[5] == -0.05)
    m.Equation(x[6] == 0.1)
    m.Equation(x[7] == 0)
    m.Minimize((d0 + d5)**2 + (d1 + d6)**2 + (d2 + d7)**2 + (d3 + d8)**2 + (d4 + d9)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
