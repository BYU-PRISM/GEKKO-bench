"""kall_congruentcircles_c31

Set:          X2, MINLPLib
Application:  Geometry
Type:         NLP, minimize
Solver size:  24 variables (0 integer), 16 equations, 14 slacks
Model:        10 variables, 16 constraints (2 equalities), 24 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    0.6438055098, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       kall_congruentcircles_c31.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.5, lb=0.5, ub=7.5))
    x.append(m.Var(0.5, lb=0.5, ub=3.5))
    x.append(m.Var(0.5, lb=0.5, ub=7.5))
    x.append(m.Var(0.5, lb=0.5, ub=3.5))
    x.append(m.Var(0.5, lb=0.5, ub=7.5))
    x.append(m.Var(0.5, lb=0.5, ub=3.5))
    x.append(m.Var(0, lb=0, ub=8))
    x.append(m.Var(0, lb=0, ub=4))
    x.append(m.Var(0.25, lb=0.25, ub=32))
    x.append(m.Var(0, lb=0, ub=32))
    m.Equation(x[8] - x[6]*x[7] == 0)
    m.Equation((x[0] - x[2])*(x[0] - x[2]) + (x[1] - x[3])*(x[1] - x[3]) >= 1)
    m.Equation((x[0] - x[4])*(x[0] - x[4]) + (x[1] - x[5])*(x[1] - x[5]) >= 1)
    m.Equation((x[2] - x[4])*(x[2] - x[4]) + (x[3] - x[5])*(x[3] - x[5]) >= 1)
    m.Equation(x[9] - x[8] == -2.35619449019234)
    m.Equation(x[0] - x[6] <= -0.5)
    m.Equation(x[1] - x[7] <= -0.5)
    m.Equation(x[2] - x[6] <= -0.5)
    m.Equation(x[3] - x[7] <= -0.5)
    m.Equation(x[4] - x[6] <= -0.5)
    m.Equation(x[5] - x[7] <= -0.5)
    m.Equation(x[0] <= 4)
    m.Equation(x[1] <= 2)
    m.Equation(x[0] - x[2] <= 0)
    m.Equation(x[0] - x[4] <= 0)
    m.Equation(x[2] - x[4] <= 0)
    m.Minimize(x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
