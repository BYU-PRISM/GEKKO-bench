"""makela3

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear minmax problem in twenty variables
Type:         NLP, minimize
Solver size:  41 variables (0 integer), 20 equations, 20 slacks
Model:        21 variables, 20 constraints (0 equalities), 21 linear or quadratic nonzeros
Features:     convex; inequality constraints only; quadratic constraints
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       makela3.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1))
    x.append(m.Var(2))
    x.append(m.Var(3))
    x.append(m.Var(4))
    x.append(m.Var(5))
    x.append(m.Var(6))
    x.append(m.Var(7))
    x.append(m.Var(8))
    x.append(m.Var(9))
    x.append(m.Var(10))
    x.append(m.Var(-11))
    x.append(m.Var(-12))
    x.append(m.Var(-13))
    x.append(m.Var(-14))
    x.append(m.Var(-15))
    x.append(m.Var(-16))
    x.append(m.Var(-17))
    x.append(m.Var(-18))
    x.append(m.Var(-19))
    x.append(m.Var(-20))
    x.append(m.Var(0))
    m.Equation(x[0]**2 - x[20] <= 0)
    m.Equation(x[1]**2 - x[20] <= 0)
    m.Equation(x[2]**2 - x[20] <= 0)
    m.Equation(x[3]**2 - x[20] <= 0)
    m.Equation(x[4]**2 - x[20] <= 0)
    m.Equation(x[5]**2 - x[20] <= 0)
    m.Equation(x[6]**2 - x[20] <= 0)
    m.Equation(x[7]**2 - x[20] <= 0)
    m.Equation(x[8]**2 - x[20] <= 0)
    m.Equation(x[9]**2 - x[20] <= 0)
    m.Equation(x[10]**2 - x[20] <= 0)
    m.Equation(x[11]**2 - x[20] <= 0)
    m.Equation(x[12]**2 - x[20] <= 0)
    m.Equation(x[13]**2 - x[20] <= 0)
    m.Equation(x[14]**2 - x[20] <= 0)
    m.Equation(x[15]**2 - x[20] <= 0)
    m.Equation(x[16]**2 - x[20] <= 0)
    m.Equation(x[17]**2 - x[20] <= 0)
    m.Equation(x[18]**2 - x[20] <= 0)
    m.Equation(x[19]**2 - x[20] <= 0)
    m.Minimize(x[20])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
