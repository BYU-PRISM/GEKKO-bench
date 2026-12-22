"""pentagon

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  approximation to the problem of finding 3 points in a 2D pentagon whose minimal distance is
              maximal
Type:         NLP, minimize
Solver size:  21 variables (0 integer), 15 equations, 15 slacks
Model:        6 variables, 15 constraints (0 equalities), 27 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; functions: division
Reference:    0.00013651163752, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       pentagon.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-1))
    x.append(m.Var(0))
    x.append(m.Var(1))
    x.append(m.Var(0))
    x.append(m.Var(-1))
    x.append(m.Var(1))
    m.Equation(x[0] <= 1)
    m.Equation(0.30901699437494745*x[0] + 0.9510565162951535*x[3] <= 1)
    m.Equation(0.5877852522924732*x[3] - 0.8090169943749473*x[0] <= 1)
    m.Equation(-(0.8090169943749475*x[0]) - 0.587785252292473*x[3] <= 1)
    m.Equation(0.30901699437494723*x[0] - 0.9510565162951536*x[3] <= 1)
    m.Equation(x[1] <= 1)
    m.Equation(0.30901699437494745*x[1] + 0.9510565162951535*x[4] <= 1)
    m.Equation(0.5877852522924732*x[4] - 0.8090169943749473*x[1] <= 1)
    m.Equation(-(0.8090169943749475*x[1]) - 0.587785252292473*x[4] <= 1)
    m.Equation(0.30901699437494723*x[1] - 0.9510565162951536*x[4] <= 1)
    m.Equation(x[2] <= 1)
    m.Equation(0.30901699437494745*x[2] + 0.9510565162951535*x[5] <= 1)
    m.Equation(0.5877852522924732*x[5] - 0.8090169943749473*x[2] <= 1)
    m.Equation(-(0.8090169943749475*x[2]) - 0.587785252292473*x[5] <= 1)
    m.Equation(0.30901699437494723*x[2] - 0.9510565162951536*x[5] <= 1)
    m.Minimize(1/((x[0] - x[1])**2 + (x[3] - x[4])**2)**8 + 1/((x[0] - x[2])**2 + (x[3] - x[5])**2)**8
        + 1/((x[2] - x[1])**2 + (x[5] - x[4])**2)**8)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
