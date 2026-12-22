"""linear

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  24 variables (0 integer), 20 equations, 0 slacks
Model:        24 variables, 20 constraints (20 equalities), 100 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; nonsmooth
Reference:    89.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       linear.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=-100, ub=100) for _ in range(2)]
    x.append(m.Var(-92, lb=-100, ub=100))
    x.append(m.Var(-94, lb=-100, ub=100))
    x.append(m.Var(0, lb=-100, ub=100))
    x.append(m.Var(-94, lb=-100, ub=100))
    x.append(m.Var(-96, lb=-100, ub=100))
    x.append(m.Var(-83, lb=-100, ub=100))
    x.append(m.Var(-90, lb=-100, ub=100))
    x.append(m.Var(-93, lb=-100, ub=100))
    x += [m.Var(0, lb=-100, ub=100) for _ in range(6)]
    x.append(m.Var(-84, lb=-100, ub=100))
    x.append(m.Var(-83, lb=-100, ub=100))
    x.append(m.Var(-92, lb=-100, ub=100))
    x.append(m.Var(0, lb=-100, ub=100))
    x += [m.Var(1) for _ in range(4)]
    m.Equation(x[0] + x[20] + 85*x[21] + 76*x[22] + 44*x[23] == 99)
    m.Equation(x[1] + x[20] + 82*x[21] + 78*x[22] + 42*x[23] == 93)
    m.Equation(x[2] + x[20] + 75*x[21] + 73*x[22] + 42*x[23] == 99)
    m.Equation(x[3] + x[20] + 74*x[21] + 72*x[22] + 44*x[23] == 97)
    m.Equation(x[4] + x[20] + 76*x[21] + 73*x[22] + 43*x[23] == 90)
    m.Equation(x[5] + x[20] + 74*x[21] + 69*x[22] + 46*x[23] == 96)
    m.Equation(x[6] + x[20] + 73*x[21] + 69*x[22] + 46*x[23] == 93)
    m.Equation(x[7] + x[20] + 96*x[21] + 80*x[22] + 36*x[23] == 130)
    m.Equation(x[8] + x[20] + 93*x[21] + 78*x[22] + 36*x[23] == 118)
    m.Equation(x[9] + x[20] + 70*x[21] + 73*x[22] + 37*x[23] == 88)
    m.Equation(x[10] + x[20] + 82*x[21] + 71*x[22] + 46*x[23] == 89)
    m.Equation(x[11] + x[20] + 80*x[21] + 72*x[22] + 45*x[23] == 93)
    m.Equation(x[12] + x[20] + 77*x[21] + 76*x[22] + 42*x[23] == 94)
    m.Equation(x[13] + x[20] + 67*x[21] + 76*x[22] + 50*x[23] == 75)
    m.Equation(x[14] + x[20] + 82*x[21] + 70*x[22] + 48*x[23] == 84)
    m.Equation(x[15] + x[20] + 76*x[21] + 76*x[22] + 41*x[23] == 91)
    m.Equation(x[16] + x[20] + 74*x[21] + 78*x[22] + 31*x[23] == 100)
    m.Equation(x[17] + x[20] + 71*x[21] + 80*x[22] + 29*x[23] == 98)
    m.Equation(x[18] + x[20] + 70*x[21] + 83*x[22] + 39*x[23] == 101)
    m.Equation(x[19] + x[20] + 64*x[21] + 79*x[22] + 38*x[23] == 80)
    m.Minimize(m.abs(x[0]) + m.abs(x[1]) + m.abs(x[2]) + m.abs(x[3]) + m.abs(x[4]) + m.abs(x[5]) + m.abs(x[6])
        + m.abs(x[7]) + m.abs(x[8]) + m.abs(x[9]) + m.abs(x[10]) + m.abs(x[11]) + m.abs(x[12])
        + m.abs(x[13]) + m.abs(x[14]) + m.abs(x[15]) + m.abs(x[16]) + m.abs(x[17]) + m.abs(x[18])
        + m.abs(x[19]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
