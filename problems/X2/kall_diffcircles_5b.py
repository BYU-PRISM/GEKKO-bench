"""kall_diffcircles_5b

Set:          X2, MINLPLib
Application:  Geometry
Type:         NLP, minimize
Solver size:  36 variables (0 integer), 24 equations, 22 slacks
Model:        14 variables, 24 constraints (2 equalities), 26 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    5.116178901, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       kall_diffcircles_5b.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1.2, lb=1.2, ub=16.8))
    x.append(m.Var(1.2, lb=1.2, ub=3.8))
    x.append(m.Var(0.6, lb=0.6, ub=17.4))
    x.append(m.Var(0.6, lb=0.6, ub=4.4))
    x.append(m.Var(0.8, lb=0.8, ub=17.2))
    x.append(m.Var(0.8, lb=0.8, ub=4.2))
    x.append(m.Var(1.7, lb=1.7, ub=16.3))
    x.append(m.Var(1.7, lb=1.7, ub=3.3))
    x.append(m.Var(0.5, lb=0.5, ub=17.5))
    x.append(m.Var(0.5, lb=0.5, ub=4.5))
    x.append(m.Var(0, lb=0, ub=18))
    x.append(m.Var(0, lb=0, ub=5))
    x.append(m.Var(2.89, lb=2.89, ub=90))
    x.append(m.Var(0, lb=0, ub=90))
    m.Equation(x[12] - x[10]*x[11] == 0)
    m.Equation((x[0] - x[2])*(x[0] - x[2]) + (x[1] - x[3])*(x[1] - x[3]) >= 3.24)
    m.Equation((x[0] - x[4])*(x[0] - x[4]) + (x[1] - x[5])*(x[1] - x[5]) >= 4)
    m.Equation((x[0] - x[6])*(x[0] - x[6]) + (x[1] - x[7])*(x[1] - x[7]) >= 8.41)
    m.Equation((x[0] - x[8])*(x[0] - x[8]) + (x[1] - x[9])*(x[1] - x[9]) >= 2.89)
    m.Equation((x[2] - x[4])*(x[2] - x[4]) + (x[3] - x[5])*(x[3] - x[5]) >= 1.96)
    m.Equation((x[2] - x[6])*(x[2] - x[6]) + (x[3] - x[7])*(x[3] - x[7]) >= 5.29)
    m.Equation((x[2] - x[8])*(x[2] - x[8]) + (x[3] - x[9])*(x[3] - x[9]) >= 1.21)
    m.Equation((x[4] - x[6])*(x[4] - x[6]) + (x[5] - x[7])*(x[5] - x[7]) >= 6.25)
    m.Equation((x[4] - x[8])*(x[4] - x[8]) + (x[5] - x[9])*(x[5] - x[9]) >= 1.69)
    m.Equation((x[6] - x[8])*(x[6] - x[8]) + (x[7] - x[9])*(x[7] - x[9]) >= 4.84)
    m.Equation(x[13] - x[12] == -17.530087007031)
    m.Equation(x[0] - x[10] <= -1.2)
    m.Equation(x[1] - x[11] <= -1.2)
    m.Equation(x[2] - x[10] <= -0.6)
    m.Equation(x[3] - x[11] <= -0.6)
    m.Equation(x[4] - x[10] <= -0.8)
    m.Equation(x[5] - x[11] <= -0.8)
    m.Equation(x[6] - x[10] <= -1.7)
    m.Equation(x[7] - x[11] <= -1.7)
    m.Equation(x[8] - x[10] <= -0.5)
    m.Equation(x[9] - x[11] <= -0.5)
    m.Equation(x[0] <= 9)
    m.Equation(x[1] <= 2.5)
    m.Minimize(x[13])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
