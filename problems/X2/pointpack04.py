"""pointpack04

Set:          X2, MINLPLib
Application:  Geometry
Type:         NLP, maximize
Solver size:  19 variables (0 integer), 10 equations, 10 slacks
Model:        9 variables, 10 constraints (0 equalities), 15 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; quadratic constraints
Reference:    0.9999999995, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       pointpack04.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.5, lb=0.5, ub=1) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1) for _ in range(6)]
    x.append(m.Var(0))
    m.Equation(x[8] + 2*(x[0]*x[1]) - x[0]*x[0] - x[1]*x[1] - x[4]*x[4] + 2*(x[4]*x[5]) - x[5]*x[5] <= 0)
    m.Equation(x[8] + 2*(x[0]*x[2]) - x[0]*x[0] - x[2]*x[2] - x[4]*x[4] + 2*(x[4]*x[6]) - x[6]*x[6] <= 0)
    m.Equation(x[8] + 2*(x[0]*x[3]) - x[0]*x[0] - x[3]*x[3] - x[4]*x[4] + 2*(x[4]*x[7]) - x[7]*x[7] <= 0)
    m.Equation(x[8] + 2*(x[1]*x[2]) - x[1]*x[1] - x[2]*x[2] - x[5]*x[5] + 2*(x[5]*x[6]) - x[6]*x[6] <= 0)
    m.Equation(x[8] + 2*(x[1]*x[3]) - x[1]*x[1] - x[3]*x[3] - x[5]*x[5] + 2*(x[5]*x[7]) - x[7]*x[7] <= 0)
    m.Equation(x[8] + 2*(x[2]*x[3]) - x[2]*x[2] - x[3]*x[3] - x[6]*x[6] + 2*(x[6]*x[7]) - x[7]*x[7] <= 0)
    m.Equation(x[5] - x[4] <= 0)
    m.Equation(x[1] - x[0] <= 0)
    m.Equation(x[2] - x[1] <= 0)
    m.Equation(x[3] - x[2] <= 0)
    m.Maximize(x[8])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
