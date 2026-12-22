"""aircrfta

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  The aircraft stability problem by Rheinboldt, as a function of the elevator, aileron and rudder
              deflection controls
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 5 equations, 0 slacks
Model:        5 variables, 5 constraints (5 equalities), 13 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; no objective (feasibility); quadratic constraints
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       aircrfta.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(5)]
    m.Equation(0.107*x[1] - 3.933*x[0] + 0.126*x[2] - 9.99*x[4] - 0.727*(x[1]*x[2]) + 8.39*(x[2]*x[3])
        - 684.4*(x[3]*x[4]) + 63.5*(x[1]*x[3]) == 0)
    m.Equation(0.949*(x[0]*x[2]) - 0.987*x[1] - 22.95*x[3] + 0.173*(x[0]*x[4]) == 2.837)
    m.Equation(0.002*x[0] - 0.235*x[2] + 5.67*x[4] - 0.716*(x[0]*x[1]) - 1.578*(x[0]*x[3]) + 1.132*(x[1]*x[3]) == 0)
    m.Equation(x[1] - x[3] - x[0]*x[4] == 0.1168)
    m.Equation(x[0]*x[3] - x[2] - 0.196*x[4] == 0)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
