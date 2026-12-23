"""ship

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  structural design of a ship bulkhead
Type:         NLP, minimize
Solver size:  22 variables (0 integer), 16 equations, 12 slacks
Model:        10 variables, 16 constraints (4 equalities), 21 linear or quadratic nonzeros
Features:     convexity not established; quadratic constraints; nonlinear constraints; functions: division
              powers
Reference:    5.54091467687, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       ship.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1.2, lb=1.05) for _ in range(2)]
    x.append(m.Var(1.3, lb=1.05))
    x.append(m.Var(45.8))
    x.append(m.Var(43.2))
    x.append(m.Var(76.3939536510076))
    x += [m.Var(934.032) for _ in range(2)]
    x.append(m.Var(1011.868))
    x.append(m.Var(30.5))
    m.Equation(x[6] - 0.5*(x[9]*x[0]*(0.8*x[3] + 0.333333333333333*x[4])) == 0)
    m.Equation(x[7] - 0.5*(x[9]*x[1]*(0.8*x[3] + 0.333333333333333*x[4])) == 0)
    m.Equation(x[8] - 0.5*(x[9]*x[2]*(0.8*x[3] + 0.333333333333333*x[4])) == 0)
    m.Equation((x[5] - x[3])**2 - x[4]**2 + x[9]**2 == 0)
    m.Equation(0.5*(x[6]*x[9]) - 2.2*(8.4652734375*x[5])**1.33333333333333 >= 0)
    m.Equation(0.5*(x[7]*x[9]) - 2.2*(9.65006510416667*x[5])**1.33333333333333 >= 0)
    m.Equation(0.5*(x[8]*x[9]) - 2.2*(8.8716796875*x[5])**1.33333333333333 >= 0)
    m.Equation(x[6] - 8.4652734375*x[5] >= 0)
    m.Equation(x[7] - 9.65006510416667*x[5] >= 0)
    m.Equation(x[8] - 8.8716796875*x[5] >= 0)
    m.Equation(x[0] - 0.0111771747883801*x[3] >= 0.2)
    m.Equation(x[1] - 0.0137655360411427*x[3] >= 0.2)
    m.Equation(x[2] - 0.0155663872253648*x[3] >= 0.2)
    m.Equation(x[0] - 0.0111771747883801*x[4] >= 0.2)
    m.Equation(x[1] - 0.0137655360411427*x[4] >= 0.2)
    m.Equation(x[2] - 0.0155663872253648*x[4] >= 0.2)
    m.Minimize((0.0039*x[3] + 0.0039*x[4])*(495*x[0] + 385*x[1] + 315*x[2])/x[5])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
