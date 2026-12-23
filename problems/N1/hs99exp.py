"""hs99exp

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 99 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  28 variables (0 integer), 21 equations, 0 slacks
Model:        28 variables, 21 constraints (21 equalities), 49 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; nonlinear constraints; functions: trigonometric; fixed
              variables
Reference:    -1008062500.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs99exp.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.5, lb=0, ub=1.58) for _ in range(7)]
    x.append(m.Var(0))
    x += [m.Param(0) for _ in range(3)]
    x += [m.Var(0) for _ in range(20)]
    m.Equation(x[8] - x[11] + 1250*m.cos(x[0]) == 0)
    m.Equation(x[9] + 25*x[10] - x[12] + 15625*m.sin(x[0]) == 10000)
    m.Equation(x[10] - x[13] + 1250*m.sin(x[0]) == 800)
    m.Equation(x[11] - x[14] + 1250*m.cos(x[1]) == 0)
    m.Equation(x[12] + 25*x[13] - x[15] + 15625*m.sin(x[1]) == 10000)
    m.Equation(x[13] - x[16] + 1250*m.sin(x[1]) == 800)
    m.Equation(x[14] - x[17] + 3750*m.cos(x[2]) == 0)
    m.Equation(x[15] + 50*x[16] - x[18] + 93750*m.sin(x[2]) == 40000)
    m.Equation(x[16] - x[19] + 3750*m.sin(x[2]) == 1600)
    m.Equation(x[17] - x[20] + 3750*m.cos(x[3]) == 0)
    m.Equation(x[18] + 50*x[19] - x[21] + 93750*m.sin(x[3]) == 40000)
    m.Equation(x[19] - x[22] + 3750*m.sin(x[3]) == 1600)
    m.Equation(x[20] - x[23] + 3750*m.cos(x[4]) == 0)
    m.Equation(x[21] + 50*x[22] - x[24] + 93750*m.sin(x[4]) == 40000)
    m.Equation(x[22] - x[25] + 3750*m.sin(x[4]) == 1600)
    m.Equation(x[23] - x[26] + 9000*m.cos(x[5]) == 0)
    m.Equation(x[24] + 90*x[25] - x[27] + 405000*m.sin(x[5]) == 129600)
    m.Equation(x[25] - x[28] + 9000*m.sin(x[5]) == 2880)
    m.Equation(x[26] - x[7] + 9000*m.cos(x[6]) == 0)
    m.Equation(x[27] + 90*x[28] - x[29] + 405000*m.sin(x[6]) == 100000)
    m.Equation(x[28] - x[30] + 9000*m.sin(x[6]) == 1000)
    m.Minimize(-(x[7]*x[7]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
