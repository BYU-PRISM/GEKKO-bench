"""st_e30

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  22 variables (0 integer), 15 equations, 8 slacks
Model:        14 variables, 15 constraints (7 equalities), 29 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -1.58113883, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       st_e30.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=-1, ub=1) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=3) for _ in range(3)]
    x += [m.Var(0, lb=-1, ub=1) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=3))
    m.Equation(x[9] - x[7] - x[5]*x[0] == 0)
    m.Equation(x[10] - x[8] - x[5]*x[1] == 0)
    m.Equation(x[11] - x[7] - x[6]*x[0] - x[4]*x[2] == 0)
    m.Equation(x[12] - x[8] - x[6]*x[1] - x[4]*x[3] == 0)
    m.Equation(x[0]**2 + x[1]**2 == 1)
    m.Equation(x[1] + x[2] == 0)
    m.Equation(x[3] - x[0] == 0)
    m.Equation(x[13] - x[5] <= 0)
    m.Equation(x[13] - x[4] <= 0)
    m.Equation(2*x[7] + x[8] >= -1)
    m.Equation(2*x[9] + x[10] >= -1)
    m.Equation(2*x[11] + x[12] >= -1)
    m.Equation(x[7] + x[8] <= 1)
    m.Equation(x[9] + x[10] <= 1)
    m.Equation(x[11] + x[12] <= 1)
    m.Minimize(-x[13])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
