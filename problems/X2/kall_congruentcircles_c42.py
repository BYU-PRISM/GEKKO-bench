"""kall_congruentcircles_c42

Set:          X2, MINLPLib
Application:  Geometry
Type:         NLP, minimize
Solver size:  34 variables (0 integer), 24 equations, 22 slacks
Model:        12 variables, 24 constraints (2 equalities), 34 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    0.858407346, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       kall_congruentcircles_c42.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.5, lb=0.5, ub=3.5))
    x.append(m.Var(0.5, lb=0.5, ub=1.5))
    x.append(m.Var(0.5, lb=0.5, ub=3.5))
    x.append(m.Var(0.5, lb=0.5, ub=1.5))
    x.append(m.Var(0.5, lb=0.5, ub=3.5))
    x.append(m.Var(0.5, lb=0.5, ub=1.5))
    x.append(m.Var(0.5, lb=0.5, ub=3.5))
    x.append(m.Var(0.5, lb=0.5, ub=1.5))
    x.append(m.Var(0, lb=0, ub=4))
    x.append(m.Var(0, lb=0, ub=2))
    x.append(m.Var(0.25, lb=0.25, ub=8))
    x.append(m.Var(0, lb=0, ub=8))
    m.Equation(x[10] - x[8]*x[9] == 0)
    m.Equation((x[0] - x[2])*(x[0] - x[2]) + (x[1] - x[3])*(x[1] - x[3]) >= 1)
    m.Equation((x[0] - x[4])*(x[0] - x[4]) + (x[1] - x[5])*(x[1] - x[5]) >= 1)
    m.Equation((x[0] - x[6])*(x[0] - x[6]) + (x[1] - x[7])*(x[1] - x[7]) >= 1)
    m.Equation((x[2] - x[4])*(x[2] - x[4]) + (x[3] - x[5])*(x[3] - x[5]) >= 1)
    m.Equation((x[2] - x[6])*(x[2] - x[6]) + (x[3] - x[7])*(x[3] - x[7]) >= 1)
    m.Equation((x[4] - x[6])*(x[4] - x[6]) + (x[5] - x[7])*(x[5] - x[7]) >= 1)
    m.Equation(x[11] - x[10] == -3.14159265358979)
    m.Equation(x[0] - x[8] <= -0.5)
    m.Equation(x[1] - x[9] <= -0.5)
    m.Equation(x[2] - x[8] <= -0.5)
    m.Equation(x[3] - x[9] <= -0.5)
    m.Equation(x[4] - x[8] <= -0.5)
    m.Equation(x[5] - x[9] <= -0.5)
    m.Equation(x[6] - x[8] <= -0.5)
    m.Equation(x[7] - x[9] <= -0.5)
    m.Equation(x[0] <= 2)
    m.Equation(x[1] <= 1)
    m.Equation(x[0] - x[2] <= 0)
    m.Equation(x[0] - x[4] <= 0)
    m.Equation(x[0] - x[6] <= 0)
    m.Equation(x[2] - x[4] <= 0)
    m.Equation(x[2] - x[6] <= 0)
    m.Equation(x[4] - x[6] <= 0)
    m.Minimize(x[11])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
