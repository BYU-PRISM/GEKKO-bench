"""ex8_4_5

Set:          X2, MINLPLib
Application:  parameter estimation in implicit models
Type:         NLP, minimize
Solver size:  15 variables (0 integer), 11 equations, 0 slacks
Model:        15 variables, 11 constraints (11 equalities), 11 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; nonlinear constraints; functions: division
Reference:    0.0003074859878, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex8_4_5.nl
Also in:      N5/ex8_4_5
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.045597259173, lb=-0.2892, ub=0.2893))
    x.append(m.Var(0.2841704630615, lb=-0.2892, ub=0.2893))
    x.append(m.Var(0.1517618951595, lb=-0.2892, ub=0.2893))
    x.append(m.Var(-0.2135943985845, lb=-0.2892, ub=0.2893))
    x.append(m.Var(0.18256988528, lb=0.1757, ub=0.2157))
    x.append(m.Var(0.20843066832, lb=0.1747, ub=0.2147))
    x.append(m.Var(0.17551501424, lb=0.1535, ub=0.1935))
    x.append(m.Var(0.15204551616, lb=0.14, ub=0.18))
    x.append(m.Var(0.07608848468, lb=0.0644, ub=0.1044))
    x.append(m.Var(0.05166211468, lb=0.0427, ub=0.0827))
    x.append(m.Var(0.03959322016, lb=0.0256, ub=0.0656))
    x.append(m.Var(0.04845081388, lb=0.0142, ub=0.0542))
    x.append(m.Var(0.01498454892, lb=0.0123, ub=0.0523))
    x.append(m.Var(0.02350842676, lb=0.0035, ub=0.0435))
    x.append(m.Var(0.04452470508, lb=0.0046, ub=0.0446))
    m.Equation(x[0]*(4*x[1] + 16)/(4*x[2] + x[3] + 16) - x[4] == 0)
    m.Equation(x[0]*(2*x[1] + 4)/(2*x[2] + x[3] + 4) - x[5] == 0)
    m.Equation(x[0]*(x[1] + 1)/(x[2] + x[3] + 1) - x[6] == 0)
    m.Equation(x[0]*(0.5*x[1] + 0.25)/(0.5*x[2] + x[3] + 0.25) - x[7] == 0)
    m.Equation(x[0]*(0.25*x[1] + 0.0625)/(0.25*x[2] + x[3] + 0.0625) - x[8] == 0)
    m.Equation(x[0]*(0.166666666666667*x[1] + 0.0277777777777778)/(0.166666666666667*x[2] + x[3] + 0.0277777777777778)
        - x[9] == 0)
    m.Equation(x[0]*(0.125*x[1] + 0.015625)/(0.125*x[2] + x[3] + 0.015625) - x[10] == 0)
    m.Equation(x[0]*(0.1*x[1] + 0.01)/(0.1*x[2] + x[3] + 0.01) - x[11] == 0)
    m.Equation(x[0]*(0.0833333333333333*x[1] + 0.00694444444444444)/(0.0833333333333333*x[2] + x[3] + 0.00694444444444444)
        - x[12] == 0)
    m.Equation(x[0]*(0.0714285714285714*x[1] + 0.00510204081632653)/(0.0714285714285714*x[2] + x[3] + 0.00510204081632653)
        - x[13] == 0)
    m.Equation(x[0]*(0.0625*x[1] + 0.00390625)/(0.0625*x[2] + x[3] + 0.00390625) - x[14] == 0)
    m.Minimize((x[4] - 0.1957)**2 + (x[5] - 0.1947)**2 + (x[6] - 0.1735)**2 + (x[7] - 0.16)**2 + (x[8] - 0.0844)**2
        + (x[9] - 0.0627)**2 + (x[10] - 0.0456)**2 + (x[11] - 0.0342)**2 + (x[12] - 0.0323)**2
        + (x[13] - 0.0235)**2 + (x[14] - 0.0246)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
