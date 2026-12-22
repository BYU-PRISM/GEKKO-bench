"""ssnlbeam

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  optimal control version of the Singly Supported NonLinear BEAM problem. The energy of a beam of
              length 1 compressed by a force P is to be minimized
Type:         NLP, minimize
Solver size:  31 variables (0 integer), 20 equations, 0 slacks
Model:        31 variables, 20 constraints (20 equalities), 60 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; nonlinear constraints; functions:
              trigonometric; fixed variables
Reference:    337.772465744, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ssnlbeam.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.05, lb=-1, ub=1))
    x.append(m.Var(0.04975020826390129, lb=-1, ub=1))
    x.append(m.Var(0.04900332889206208, lb=-1, ub=1))
    x.append(m.Var(0.047766824456280305, lb=-1, ub=1))
    x.append(m.Var(0.04605304970014426, lb=-1, ub=1))
    x.append(m.Var(0.04387912809451864, lb=-1, ub=1))
    x.append(m.Var(0.041266780745483914, lb=-1, ub=1))
    x.append(m.Var(0.038242109364224425, lb=-1, ub=1))
    x.append(m.Var(0.03483533546735827, lb=-1, ub=1))
    x.append(m.Var(0.03108049841353322, lb=-1, ub=1))
    x.append(m.Var(0.027015115293406985, lb=-1, ub=1))
    x += [m.Var(0) for _ in range(11)]
    x.append(m.Param(0))
    x.append(m.Var(0.04975020826390129, lb=-0.05, ub=0.05))
    x.append(m.Var(0.04900332889206208, lb=-0.05, ub=0.05))
    x.append(m.Var(0.047766824456280305, lb=-0.05, ub=0.05))
    x.append(m.Var(0.04605304970014426, lb=-0.05, ub=0.05))
    x.append(m.Var(0.04387912809451864, lb=-0.05, ub=0.05))
    x.append(m.Var(0.041266780745483914, lb=-0.05, ub=0.05))
    x.append(m.Var(0.038242109364224425, lb=-0.05, ub=0.05))
    x.append(m.Var(0.03483533546735827, lb=-0.05, ub=0.05))
    x.append(m.Var(0.03108049841353322, lb=-0.05, ub=0.05))
    x.append(m.Param(0))
    m.Equation(x[23] - x[22] - 0.05*m.sin(x[1]) - 0.05*m.sin(x[0]) == 0)
    m.Equation(x[24] - x[23] - 0.05*m.sin(x[2]) - 0.05*m.sin(x[1]) == 0)
    m.Equation(x[25] - x[24] - 0.05*m.sin(x[3]) - 0.05*m.sin(x[2]) == 0)
    m.Equation(x[26] - x[25] - 0.05*m.sin(x[4]) - 0.05*m.sin(x[3]) == 0)
    m.Equation(x[27] - x[26] - 0.05*m.sin(x[5]) - 0.05*m.sin(x[4]) == 0)
    m.Equation(x[28] - x[27] - 0.05*m.sin(x[6]) - 0.05*m.sin(x[5]) == 0)
    m.Equation(x[29] - x[28] - 0.05*m.sin(x[7]) - 0.05*m.sin(x[6]) == 0)
    m.Equation(x[30] - x[29] - 0.05*m.sin(x[8]) - 0.05*m.sin(x[7]) == 0)
    m.Equation(x[31] - x[30] - 0.05*m.sin(x[9]) - 0.05*m.sin(x[8]) == 0)
    m.Equation(x[32] - x[31] - 0.05*m.sin(x[10]) - 0.05*m.sin(x[9]) == 0)
    m.Equation(x[1] - x[0] - 0.05*x[11] - 0.05*x[12] == 0)
    m.Equation(x[2] - x[1] - 0.05*x[12] - 0.05*x[13] == 0)
    m.Equation(x[3] - x[2] - 0.05*x[13] - 0.05*x[14] == 0)
    m.Equation(x[4] - x[3] - 0.05*x[14] - 0.05*x[15] == 0)
    m.Equation(x[5] - x[4] - 0.05*x[15] - 0.05*x[16] == 0)
    m.Equation(x[6] - x[5] - 0.05*x[16] - 0.05*x[17] == 0)
    m.Equation(x[7] - x[6] - 0.05*x[17] - 0.05*x[18] == 0)
    m.Equation(x[8] - x[7] - 0.05*x[18] - 0.05*x[19] == 0)
    m.Equation(x[9] - x[8] - 0.05*x[19] - 0.05*x[20] == 0)
    m.Equation(x[10] - x[9] - 0.05*x[20] - 0.05*x[21] == 0)
    m.Minimize(0.05*(x[12]*x[12]) + 0.05*(x[11]*x[11]) + 17.5*m.cos(x[1]) + 17.5*m.cos(x[0]) + 0.05*(x[13]*x[13])
        + 0.05*(x[12]*x[12]) + 17.5*m.cos(x[2]) + 17.5*m.cos(x[1]) + 0.05*(x[14]*x[14])
        + 0.05*(x[13]*x[13]) + 17.5*m.cos(x[3]) + 17.5*m.cos(x[2]) + 0.05*(x[15]*x[15])
        + 0.05*(x[14]*x[14]) + 17.5*m.cos(x[4]) + 17.5*m.cos(x[3]) + 0.05*(x[16]*x[16])
        + 0.05*(x[15]*x[15]) + 17.5*m.cos(x[5]) + 17.5*m.cos(x[4]) + 0.05*(x[17]*x[17])
        + 0.05*(x[16]*x[16]) + 17.5*m.cos(x[6]) + 17.5*m.cos(x[5]) + 0.05*(x[18]*x[18])
        + 0.05*(x[17]*x[17]) + 17.5*m.cos(x[7]) + 17.5*m.cos(x[6]) + 0.05*(x[19]*x[19])
        + 0.05*(x[18]*x[18]) + 17.5*m.cos(x[8]) + 17.5*m.cos(x[7]) + 0.05*(x[20]*x[20])
        + 0.05*(x[19]*x[19]) + 17.5*m.cos(x[9]) + 17.5*m.cos(x[8]) + 0.05*(x[21]*x[21])
        + 0.05*(x[20]*x[20]) + 17.5*m.cos(x[10]) + 17.5*m.cos(x[9]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
