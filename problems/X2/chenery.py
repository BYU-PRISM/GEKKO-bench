"""chenery

Set:          X2, MINLPLib
Application:  Production
Type:         NLP, minimize
Solver size:  49 variables (0 integer), 38 equations, 6 slacks
Model:        43 variables, 38 constraints (32 equalities), 76 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; nonlinear constraints; functions: division powers
Reference:    -1058.919856, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       chenery.nl
Also in:      N5/chenery
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(200, lb=0, ub=2000) for _ in range(4)]
    x += [m.Var(3, lb=0.1, ub=100) for _ in range(4)]
    x.append(m.Var(0.283078383128534, lb=0, ub=1))
    x.append(m.Var(0.383990781960791, lb=0, ub=1))
    x.append(m.Var(0.309951359679435, lb=0, ub=1))
    x.append(m.Var(0.580992426342466, lb=0, ub=1))
    x.append(m.Var(0.22769870931466, lb=0, ub=1))
    x.append(m.Var(0.249861958624235, lb=0, ub=1))
    x.append(m.Var(0.617797527645794, lb=0, ub=1))
    x.append(m.Var(0.428786587425074, lb=0, ub=1))
    x += [m.Var(0, lb=0, ub=400) for _ in range(6)]
    x += [m.Var(1, lb=0, ub=4) for _ in range(4)]
    x.append(m.Var(1.1, lb=0, ub=4))
    x.append(m.Var(1, lb=0, ub=4))
    x += [m.Var(3.5, lb=0.25, ub=4) for _ in range(2)]
    x.append(m.Var(0.3, lb=0.01))
    x.append(m.Var(0.171804999139287, lb=0.001))
    x.append(m.Var(0.349221638418406, lb=0.001))
    x.append(m.Var(15.7837604335036, lb=0.001))
    x.append(m.Var(0.00311417990544524, lb=0.001))
    x.append(m.Var(1.08002386572984, lb=0, ub=100))
    x.append(m.Var(1.25850763714561, lb=0, ub=100))
    x.append(m.Var(2.47224270643972, lb=0, ub=100))
    x.append(m.Var(2.08174548233022, lb=0, ub=100))
    x += [m.Var(250, lb=0, ub=2000) for _ in range(4)]
    m.Equation(x[22]*x[19] - x[25]*x[16] + x[23]*x[20] - x[26]*x[17] + x[24]*x[21] - x[27]*x[18] <= 0)
    m.Equation(x[39] - 100*(x[30]*x[4])**(-0.674) == 0)
    m.Equation(x[40] - 230*(x[30]*x[5])**(-0.246) == 0)
    m.Equation(x[41] - 220*(x[30]*x[6])**(-0.587) == 0)
    m.Equation(x[42] - 450*(x[30]*x[7])**(-0.352) == 0)
    m.Equation(x[8]*x[0] + x[9]*x[1] + x[10]*x[2] + x[11]*x[3] <= 750)
    m.Equation(x[12]*x[0] + x[13]*x[1] + x[14]*x[2] + x[15]*x[3] == 500)
    m.Equation(x[31] - (2.06748466257669*x[29])**(-0.89) == 0)
    m.Equation(x[32] - (1.25733634311512*x[29])**(-0.71) == 0)
    m.Equation(x[33] - (0.00908173562058528*x[29])**(-0.8) == 0)
    m.Equation(x[34] - (124.31328320802*x[29])**(-0.95) == 0)
    m.Equation(3.97*x[8] - (0.326/x[31] + 0.674)**0.123595505617978 == 0)
    m.Equation(3.33*x[9] - (0.443/x[32] + 0.557)**0.408450704225352 == 0)
    m.Equation(1.67*x[10] - (0.991/x[33] + 0.00900000000000001)**0.25 == 0)
    m.Equation(1.84*x[11] - (0.00798/x[34] + 0.99202)**0.0526315789473684 == 0)
    m.Equation(3.97*x[12] - (0.674*x[31] + 0.326)**0.123595505617978 == 0)
    m.Equation(3.33*x[13] - (0.557*x[32] + 0.443)**0.408450704225352 == 0)
    m.Equation(1.67*x[14] - (0.00900000000000001*x[33] + 0.991)**0.25 == 0)
    m.Equation(1.84*x[15] - (0.99202*x[34] + 0.00798)**0.0526315789473684 == 0)
    m.Equation(x[35] - x[8] - x[28]*x[12] == 0)
    m.Equation(x[36] - x[9] - x[28]*x[13] == 0)
    m.Equation(x[37] - x[10] - x[28]*x[14] == 0)
    m.Equation(x[38] - x[11] - x[28]*x[15] == 0)
    m.Equation(x[0] - x[16] + x[19] - x[39] >= 0)
    m.Equation(x[1] - 0.1*x[0] - x[17] + x[20] - x[40] >= 0)
    m.Equation(x[2] - 0.2*x[0] - 0.1*x[1] - x[18] + x[21] - x[41] >= 0)
    m.Equation(x[3] - 0.2*x[0] - 0.3*x[1] - 0.1*x[2] - x[42] >= 0)
    m.Equation(x[22] - 0.005*x[19] == 1)
    m.Equation(x[23] - 0.0157*x[20] == 1)
    m.Equation(x[24] - 0.00178*x[21] == 1)
    m.Equation(0.005*x[16] + x[25] == 1)
    m.Equation(0.001*x[17] + x[26] == 1.1)
    m.Equation(0.01*x[18] + x[27] == 1)
    m.Equation(x[4] - 0.1*x[5] - 0.2*x[6] - 0.2*x[7] - x[35] == 0)
    m.Equation(x[5] - 0.1*x[6] - 0.3*x[7] - x[36] == 0)
    m.Equation(x[6] - 0.1*x[7] - x[37] == 0)
    m.Equation(x[7] - x[38] == 0)
    m.Equation(x[29] - x[28] == 0)
    m.Minimize(-x[39] - x[40] - x[41] - x[42])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
