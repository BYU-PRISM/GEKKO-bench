"""ramsey

Set:          X2, MINLPLib
Application:  Portfolio Optimization
Type:         NLP, minimize
Solver size:  32 variables (0 integer), 22 equations, 1 slack
Model:        31 variables, 22 constraints (21 equalities), 54 linear or quadratic nonzeros
Features:     nonconvex; nonlinear constraints; functions: log powers; fixed variables
Reference:    -2.487468639, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ramsey.nl
Also in:      N5/ramsey
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Param(3))
    x += [m.Var(3, lb=3) for _ in range(10)]
    x += [m.Var(0.95, lb=0.95) for _ in range(11)]
    x.append(m.Param(0.05))
    x.append(m.Var(0.05, lb=0.05, ub=0.0575))
    x.append(m.Var(0.05, lb=0.05, ub=0.066125))
    x.append(m.Var(0.05, lb=0.05, ub=0.07604375))
    x.append(m.Var(0.05, lb=0.05, ub=0.0874503125))
    x.append(m.Var(0.05, lb=0.05, ub=0.100567859375))
    x.append(m.Var(0.05, lb=0.05, ub=0.11565303828125))
    x.append(m.Var(0.05, lb=0.05, ub=0.133000994023437))
    x.append(m.Var(0.05, lb=0.05, ub=0.152951143126953))
    x.append(m.Var(0.05, lb=0.05, ub=0.175893814595996))
    x.append(m.Var(0.05, lb=0.05, ub=0.202277886785395))
    m.Equation(0.759835685651593*x[0]**0.25 - x[11] - x[22] == 0)
    m.Equation(0.77686866556676*x[1]**0.25 - x[12] - x[23] == 0)
    m.Equation(0.794283468039448*x[2]**0.25 - x[13] - x[24] == 0)
    m.Equation(0.812088652256959*x[3]**0.25 - x[14] - x[25] == 0)
    m.Equation(0.830292969275008*x[4]**0.25 - x[15] - x[26] == 0)
    m.Equation(0.848905366318769*x[5]**0.25 - x[16] - x[27] == 0)
    m.Equation(0.867934991180342*x[6]**0.25 - x[17] - x[28] == 0)
    m.Equation(0.88739119671479*x[7]**0.25 - x[18] - x[29] == 0)
    m.Equation(0.907283545436972*x[8]**0.25 - x[19] - x[30] == 0)
    m.Equation(0.92762181422141*x[9]**0.25 - x[20] - x[31] == 0)
    m.Equation(0.948415999107521*x[10]**0.25 - x[21] - x[32] == 0)
    m.Equation(x[1] - x[0] - x[22] == 0)
    m.Equation(x[2] - x[1] - x[23] == 0)
    m.Equation(x[3] - x[2] - x[24] == 0)
    m.Equation(x[4] - x[3] - x[25] == 0)
    m.Equation(x[5] - x[4] - x[26] == 0)
    m.Equation(x[6] - x[5] - x[27] == 0)
    m.Equation(x[7] - x[6] - x[28] == 0)
    m.Equation(x[8] - x[7] - x[29] == 0)
    m.Equation(x[9] - x[8] - x[30] == 0)
    m.Equation(x[10] - x[9] - x[31] == 0)
    m.Equation(0.03*x[10] - x[32] <= 0)
    m.Minimize(-(0.95*m.log(x[11])) - 0.9025*m.log(x[12]) - 0.857375*m.log(x[13]) - 0.81450625*m.log(x[14])
        - 0.7737809375*m.log(x[15]) - 0.735091890625*m.log(x[16]) - 0.69833729609375*m.log(x[17])
        - 0.663420431289062*m.log(x[18]) - 0.630249409724609*m.log(x[19]) - 0.598736939238379*m.log(x[20])
        - 11.3760018455292*m.log(x[21]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
