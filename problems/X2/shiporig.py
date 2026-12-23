"""shiporig

Set:          X2, MINLPLib
Application:  Structural Optimization
Type:         NLP, minimize
Solver size:  23 variables (0 integer), 17 equations, 13 slacks
Model:        10 variables, 17 constraints (4 equalities), 25 linear or quadratic nonzeros
Features:     nonconvex; nonlinear constraints; functions: sqrt division powers
Reference:    5.54091471, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       shiporig.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1.2, lb=1.05) for _ in range(2)]
    x.append(m.Var(1.3, lb=1.05))
    x.append(m.Var(45.8))
    x.append(m.Var(43.2))
    x.append(m.Var(76.3939536510076, lb=1))
    x += [m.Var(934.032) for _ in range(2)]
    x.append(m.Var(1011.868))
    x.append(m.Var(30.5))
    m.Equation(x[6] - 0.5*(x[9]*x[0]*(0.8*x[3] + 0.333333333333333*x[4])) == 0)
    m.Equation(x[7] - 0.5*(x[9]*x[1]*(0.8*x[3] + 0.333333333333333*x[4])) == 0)
    m.Equation(x[8] - 0.5*(x[9]*x[2]*(0.8*x[3] + 0.333333333333333*x[4])) == 0)
    m.Equation(x[5] - x[3] - m.sqrt(x[4]*x[4] - x[9]*x[9]) == 0)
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
    m.Equation(x[4] - x[9] >= 0)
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
