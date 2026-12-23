"""kall_circles_c7a

Set:          X2, MINLPLib
Application:  Geometry
Type:         NLP, minimize
Solver size:  87 variables (0 integer), 69 equations, 67 slacks
Model:        20 variables, 69 constraints (2 equalities), 80 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    2.662812179, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       kall_circles_c7a.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.5, lb=0.5, ub=7.5))
    x.append(m.Var(0.5, lb=0.5, ub=1.4))
    x.append(m.Var(0.5, lb=0.5, ub=7.5))
    x.append(m.Var(0.5, lb=0.5, ub=1.4))
    x.append(m.Var(0.5, lb=0.5, ub=7.5))
    x.append(m.Var(0.5, lb=0.5, ub=1.4))
    x.append(m.Var(0.5, lb=0.5, ub=7.5))
    x.append(m.Var(0.5, lb=0.5, ub=1.4))
    x.append(m.Var(0.5, lb=0.5, ub=7.5))
    x.append(m.Var(0.5, lb=0.5, ub=1.4))
    x.append(m.Var(0.5, lb=0.5, ub=7.5))
    x.append(m.Var(0.5, lb=0.5, ub=1.4))
    x.append(m.Var(0.5, lb=0.5, ub=7.5))
    x.append(m.Var(0.5, lb=0.5, ub=1.4))
    x.append(m.Var(0.7, lb=0.7, ub=7.3))
    x.append(m.Var(0.7, lb=0.7, ub=1.2))
    x.append(m.Var(0, lb=0, ub=8))
    x.append(m.Var(0, lb=0, ub=1.9))
    x.append(m.Var(0.49, lb=0.49, ub=15.2))
    x.append(m.Var(0, lb=0, ub=15.2))
    m.Equation(x[18] - x[16]*x[17] == 0)
    m.Equation((x[0] - x[2])*(x[0] - x[2]) + (x[1] - x[3])*(x[1] - x[3]) >= 1)
    m.Equation((x[0] - x[4])*(x[0] - x[4]) + (x[1] - x[5])*(x[1] - x[5]) >= 1)
    m.Equation((x[0] - x[6])*(x[0] - x[6]) + (x[1] - x[7])*(x[1] - x[7]) >= 1)
    m.Equation((x[0] - x[8])*(x[0] - x[8]) + (x[1] - x[9])*(x[1] - x[9]) >= 1)
    m.Equation((x[0] - x[10])*(x[0] - x[10]) + (x[1] - x[11])*(x[1] - x[11]) >= 1)
    m.Equation((x[0] - x[12])*(x[0] - x[12]) + (x[1] - x[13])*(x[1] - x[13]) >= 1)
    m.Equation((x[0] - x[14])*(x[0] - x[14]) + (x[1] - x[15])*(x[1] - x[15]) >= 1.44)
    m.Equation((x[2] - x[4])*(x[2] - x[4]) + (x[3] - x[5])*(x[3] - x[5]) >= 1)
    m.Equation((x[2] - x[6])*(x[2] - x[6]) + (x[3] - x[7])*(x[3] - x[7]) >= 1)
    m.Equation((x[2] - x[8])*(x[2] - x[8]) + (x[3] - x[9])*(x[3] - x[9]) >= 1)
    m.Equation((x[2] - x[10])*(x[2] - x[10]) + (x[3] - x[11])*(x[3] - x[11]) >= 1)
    m.Equation((x[2] - x[12])*(x[2] - x[12]) + (x[3] - x[13])*(x[3] - x[13]) >= 1)
    m.Equation((x[2] - x[14])*(x[2] - x[14]) + (x[3] - x[15])*(x[3] - x[15]) >= 1.44)
    m.Equation((x[4] - x[6])*(x[4] - x[6]) + (x[5] - x[7])*(x[5] - x[7]) >= 1)
    m.Equation((x[4] - x[8])*(x[4] - x[8]) + (x[5] - x[9])*(x[5] - x[9]) >= 1)
    m.Equation((x[4] - x[10])*(x[4] - x[10]) + (x[5] - x[11])*(x[5] - x[11]) >= 1)
    m.Equation((x[4] - x[12])*(x[4] - x[12]) + (x[5] - x[13])*(x[5] - x[13]) >= 1)
    m.Equation((x[4] - x[14])*(x[4] - x[14]) + (x[5] - x[15])*(x[5] - x[15]) >= 1.44)
    m.Equation((x[6] - x[8])*(x[6] - x[8]) + (x[7] - x[9])*(x[7] - x[9]) >= 1)
    m.Equation((x[6] - x[10])*(x[6] - x[10]) + (x[7] - x[11])*(x[7] - x[11]) >= 1)
    m.Equation((x[6] - x[12])*(x[6] - x[12]) + (x[7] - x[13])*(x[7] - x[13]) >= 1)
    m.Equation((x[6] - x[14])*(x[6] - x[14]) + (x[7] - x[15])*(x[7] - x[15]) >= 1.44)
    m.Equation((x[8] - x[10])*(x[8] - x[10]) + (x[9] - x[11])*(x[9] - x[11]) >= 1)
    m.Equation((x[8] - x[12])*(x[8] - x[12]) + (x[9] - x[13])*(x[9] - x[13]) >= 1)
    m.Equation((x[8] - x[14])*(x[8] - x[14]) + (x[9] - x[15])*(x[9] - x[15]) >= 1.44)
    m.Equation((x[10] - x[12])*(x[10] - x[12]) + (x[11] - x[13])*(x[11] - x[13]) >= 1)
    m.Equation((x[10] - x[14])*(x[10] - x[14]) + (x[11] - x[15])*(x[11] - x[15]) >= 1.44)
    m.Equation((x[12] - x[14])*(x[12] - x[14]) + (x[13] - x[15])*(x[13] - x[15]) >= 1.44)
    m.Equation(x[19] - x[18] == -7.03716754404114)
    m.Equation(x[0] - x[16] <= -0.5)
    m.Equation(x[1] - x[17] <= -0.5)
    m.Equation(x[2] - x[16] <= -0.5)
    m.Equation(x[3] - x[17] <= -0.5)
    m.Equation(x[4] - x[16] <= -0.5)
    m.Equation(x[5] - x[17] <= -0.5)
    m.Equation(x[6] - x[16] <= -0.5)
    m.Equation(x[7] - x[17] <= -0.5)
    m.Equation(x[8] - x[16] <= -0.5)
    m.Equation(x[9] - x[17] <= -0.5)
    m.Equation(x[10] - x[16] <= -0.5)
    m.Equation(x[11] - x[17] <= -0.5)
    m.Equation(x[12] - x[16] <= -0.5)
    m.Equation(x[13] - x[17] <= -0.5)
    m.Equation(x[14] - x[16] <= -0.7)
    m.Equation(x[15] - x[17] <= -0.7)
    m.Equation(x[0] <= 4)
    m.Equation(x[1] <= 0.95)
    m.Equation(x[0] - x[2] <= 0)
    m.Equation(x[0] - x[4] <= 0)
    m.Equation(x[0] - x[6] <= 0)
    m.Equation(x[0] - x[8] <= 0)
    m.Equation(x[0] - x[10] <= 0)
    m.Equation(x[0] - x[12] <= 0)
    m.Equation(x[2] - x[4] <= 0)
    m.Equation(x[2] - x[6] <= 0)
    m.Equation(x[2] - x[8] <= 0)
    m.Equation(x[2] - x[10] <= 0)
    m.Equation(x[2] - x[12] <= 0)
    m.Equation(x[4] - x[6] <= 0)
    m.Equation(x[4] - x[8] <= 0)
    m.Equation(x[4] - x[10] <= 0)
    m.Equation(x[4] - x[12] <= 0)
    m.Equation(x[6] - x[8] <= 0)
    m.Equation(x[6] - x[10] <= 0)
    m.Equation(x[6] - x[12] <= 0)
    m.Equation(x[8] - x[10] <= 0)
    m.Equation(x[8] - x[12] <= 0)
    m.Equation(x[10] - x[12] <= 0)
    m.Minimize(x[19])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
