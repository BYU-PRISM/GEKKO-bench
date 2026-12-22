"""kall_diffcircles_9

Set:          X2, MINLPLib
Application:  Geometry
Type:         NLP, minimize
Solver size:  79 variables (0 integer), 60 equations, 58 slacks
Model:        21 variables, 60 constraints (2 equalities), 46 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; fixed variables
Reference:    13.35028546, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       kall_diffcircles_9.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1.2, lb=1.2, ub=16.8))
    x.append(m.Var(1.2, lb=1.2, ub=2.8))
    x.append(m.Var(0.6, lb=0.6, ub=17.4))
    x.append(m.Var(0.6, lb=0.6, ub=3.4))
    x.append(m.Var(0.8, lb=0.8, ub=17.2))
    x.append(m.Var(0.8, lb=0.8, ub=3.2))
    x.append(m.Var(1.7, lb=1.7, ub=16.3))
    x.append(m.Var(1.7, lb=1.7, ub=2.3))
    x.append(m.Var(0.5, lb=0.5, ub=17.5))
    x.append(m.Var(0.5, lb=0.5, ub=3.5))
    x.append(m.Var(1.3, lb=1.3, ub=16.7))
    x.append(m.Var(1.3, lb=1.3, ub=2.7))
    x.append(m.Var(2, lb=2, ub=16))
    x.append(m.Param(2))
    x.append(m.Var(1.3, lb=1.3, ub=16.7))
    x.append(m.Var(1.3, lb=1.3, ub=2.7))
    x.append(m.Var(0.6, lb=0.6, ub=17.4))
    x.append(m.Var(0.6, lb=0.6, ub=3.4))
    x.append(m.Var(0, lb=0, ub=18))
    x.append(m.Var(0, lb=0, ub=4))
    x.append(m.Var(4, lb=4, ub=72))
    x.append(m.Var(0, lb=0, ub=72))
    m.Equation(x[20] - x[18]*x[19] == 0)
    m.Equation((x[0] - x[2])*(x[0] - x[2]) + (x[1] - x[3])*(x[1] - x[3]) >= 3.24)
    m.Equation((x[0] - x[4])*(x[0] - x[4]) + (x[1] - x[5])*(x[1] - x[5]) >= 4)
    m.Equation((x[0] - x[6])*(x[0] - x[6]) + (x[1] - x[7])*(x[1] - x[7]) >= 8.41)
    m.Equation((x[0] - x[8])*(x[0] - x[8]) + (x[1] - x[9])*(x[1] - x[9]) >= 2.89)
    m.Equation((x[0] - x[10])*(x[0] - x[10]) + (x[1] - x[11])*(x[1] - x[11]) >= 6.25)
    m.Equation((x[0] - x[12])*(x[0] - x[12]) + (x[1] - x[13])*(x[1] - x[13]) >= 10.24)
    m.Equation((x[0] - x[14])*(x[0] - x[14]) + (x[1] - x[15])*(x[1] - x[15]) >= 6.25)
    m.Equation((x[0] - x[16])*(x[0] - x[16]) + (x[1] - x[17])*(x[1] - x[17]) >= 3.24)
    m.Equation((x[2] - x[4])*(x[2] - x[4]) + (x[3] - x[5])*(x[3] - x[5]) >= 1.96)
    m.Equation((x[2] - x[6])*(x[2] - x[6]) + (x[3] - x[7])*(x[3] - x[7]) >= 5.29)
    m.Equation((x[2] - x[8])*(x[2] - x[8]) + (x[3] - x[9])*(x[3] - x[9]) >= 1.21)
    m.Equation((x[2] - x[10])*(x[2] - x[10]) + (x[3] - x[11])*(x[3] - x[11]) >= 3.61)
    m.Equation((x[2] - x[12])*(x[2] - x[12]) + (x[3] - x[13])*(x[3] - x[13]) >= 6.76)
    m.Equation((x[2] - x[14])*(x[2] - x[14]) + (x[3] - x[15])*(x[3] - x[15]) >= 3.61)
    m.Equation((x[2] - x[16])*(x[2] - x[16]) + (x[3] - x[17])*(x[3] - x[17]) >= 1.44)
    m.Equation((x[4] - x[6])*(x[4] - x[6]) + (x[5] - x[7])*(x[5] - x[7]) >= 6.25)
    m.Equation((x[4] - x[8])*(x[4] - x[8]) + (x[5] - x[9])*(x[5] - x[9]) >= 1.69)
    m.Equation((x[4] - x[10])*(x[4] - x[10]) + (x[5] - x[11])*(x[5] - x[11]) >= 4.41)
    m.Equation((x[4] - x[12])*(x[4] - x[12]) + (x[5] - x[13])*(x[5] - x[13]) >= 7.84)
    m.Equation((x[4] - x[14])*(x[4] - x[14]) + (x[5] - x[15])*(x[5] - x[15]) >= 4.41)
    m.Equation((x[4] - x[16])*(x[4] - x[16]) + (x[5] - x[17])*(x[5] - x[17]) >= 1.96)
    m.Equation((x[6] - x[8])*(x[6] - x[8]) + (x[7] - x[9])*(x[7] - x[9]) >= 4.84)
    m.Equation((x[6] - x[10])*(x[6] - x[10]) + (x[7] - x[11])*(x[7] - x[11]) >= 9)
    m.Equation((x[6] - x[12])*(x[6] - x[12]) + (x[7] - x[13])*(x[7] - x[13]) >= 13.69)
    m.Equation((x[6] - x[14])*(x[6] - x[14]) + (x[7] - x[15])*(x[7] - x[15]) >= 9)
    m.Equation((x[6] - x[16])*(x[6] - x[16]) + (x[7] - x[17])*(x[7] - x[17]) >= 5.29)
    m.Equation((x[8] - x[10])*(x[8] - x[10]) + (x[9] - x[11])*(x[9] - x[11]) >= 3.24)
    m.Equation((x[8] - x[12])*(x[8] - x[12]) + (x[9] - x[13])*(x[9] - x[13]) >= 6.25)
    m.Equation((x[8] - x[14])*(x[8] - x[14]) + (x[9] - x[15])*(x[9] - x[15]) >= 3.24)
    m.Equation((x[8] - x[16])*(x[8] - x[16]) + (x[9] - x[17])*(x[9] - x[17]) >= 1.21)
    m.Equation((x[10] - x[12])*(x[10] - x[12]) + (x[11] - x[13])*(x[11] - x[13]) >= 10.89)
    m.Equation((x[10] - x[14])*(x[10] - x[14]) + (x[11] - x[15])*(x[11] - x[15]) >= 6.76)
    m.Equation((x[10] - x[16])*(x[10] - x[16]) + (x[11] - x[17])*(x[11] - x[17]) >= 3.61)
    m.Equation((x[12] - x[14])*(x[12] - x[14]) + (x[13] - x[15])*(x[13] - x[15]) >= 10.89)
    m.Equation((x[12] - x[16])*(x[12] - x[16]) + (x[13] - x[17])*(x[13] - x[17]) >= 6.76)
    m.Equation((x[14] - x[16])*(x[14] - x[16]) + (x[15] - x[17])*(x[15] - x[17]) >= 3.61)
    m.Equation(x[21] - x[20] == -41.846014145816)
    m.Equation(x[0] - x[18] <= -1.2)
    m.Equation(x[1] - x[19] <= -1.2)
    m.Equation(x[2] - x[18] <= -0.6)
    m.Equation(x[3] - x[19] <= -0.6)
    m.Equation(x[4] - x[18] <= -0.8)
    m.Equation(x[5] - x[19] <= -0.8)
    m.Equation(x[6] - x[18] <= -1.7)
    m.Equation(x[7] - x[19] <= -1.7)
    m.Equation(x[8] - x[18] <= -0.5)
    m.Equation(x[9] - x[19] <= -0.5)
    m.Equation(x[10] - x[18] <= -1.3)
    m.Equation(x[11] - x[19] <= -1.3)
    m.Equation(x[12] - x[18] <= -2)
    m.Equation(x[13] - x[19] <= -2)
    m.Equation(x[14] - x[18] <= -1.3)
    m.Equation(x[15] - x[19] <= -1.3)
    m.Equation(x[16] - x[18] <= -0.6)
    m.Equation(x[17] - x[19] <= -0.6)
    m.Equation(x[0] <= 9)
    m.Equation(x[1] <= 2)
    m.Equation(x[2] - x[16] <= 0)
    m.Equation(x[10] - x[14] <= 0)
    m.Minimize(x[21])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
