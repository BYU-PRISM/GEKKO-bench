"""s365mod

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  problem by Walukiewicz. The original problem has been modified by the introduction of the
              parameter NEARZERO (which is equal to 0.0 in the original formulation)
Type:         NLP, minimize
Solver size:  16 variables (0 integer), 9 equations, 9 slacks
Model:        7 variables, 9 constraints (0 equalities), 4 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; quadratic constraints; nonlinear constraints; functions:
              sqrt division
Reference:    52.1399031111, local (Ipopt on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       s365mod.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(3))
    x.append(m.Var(2))
    x.append(m.Var(0.01))
    x.append(m.Var(-1.5))
    x.append(m.Var(1.5))
    x.append(m.Var(5))
    x.append(m.Var(0))
    d0 = m.Intermediate(m.sqrt(x[2]**2) + x[1]**2)
    d1 = m.Intermediate(m.sqrt(x[1]**2) + (x[2] - x[0])**2)
    m.Equation((x[3] - x[5])**2 + (x[4] - x[6])**2 >= 4)
    m.Equation((x[1]*x[3] - x[2]*x[4])/d0 >= 1)
    m.Equation((x[1]*x[5] - x[2]*x[6])/d0 >= 1)
    m.Equation((x[0]*x[1] + (x[2] - x[0])*x[4] - x[1]*x[3])/d1 >= 1)
    m.Equation((x[0]*x[1] + (x[2] - x[0])*x[6] - x[1]*x[5])/d1 >= 1)
    m.Equation(x[0] >= 0.5)
    m.Equation(x[1] >= 0.5)
    m.Equation(x[4] >= 1)
    m.Equation(x[6] >= 1)
    m.Minimize(x[0]*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
