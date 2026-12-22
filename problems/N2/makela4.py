"""makela4

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear minmax problem in twenty variables
Type:         LP, minimize
Solver size:  61 variables (0 integer), 40 equations, 40 slacks
Model:        21 variables, 40 constraints (0 equalities), 81 linear or quadratic nonzeros
Features:     inequality constraints only
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       makela4.nl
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
    m.Equation(x[0] - x[20] <= 0)
    m.Equation(x[1] - x[20] <= 0)
    m.Equation(x[2] - x[20] <= 0)
    m.Equation(x[3] - x[20] <= 0)
    m.Equation(x[4] - x[20] <= 0)
    m.Equation(x[5] - x[20] <= 0)
    m.Equation(x[6] - x[20] <= 0)
    m.Equation(x[7] - x[20] <= 0)
    m.Equation(x[8] - x[20] <= 0)
    m.Equation(x[9] - x[20] <= 0)
    m.Equation(x[10] - x[20] <= 0)
    m.Equation(x[11] - x[20] <= 0)
    m.Equation(x[12] - x[20] <= 0)
    m.Equation(x[13] - x[20] <= 0)
    m.Equation(x[14] - x[20] <= 0)
    m.Equation(x[15] - x[20] <= 0)
    m.Equation(x[16] - x[20] <= 0)
    m.Equation(x[17] - x[20] <= 0)
    m.Equation(x[18] - x[20] <= 0)
    m.Equation(x[19] - x[20] <= 0)
    m.Equation(-x[0] - x[20] <= 0)
    m.Equation(-x[1] - x[20] <= 0)
    m.Equation(-x[2] - x[20] <= 0)
    m.Equation(-x[3] - x[20] <= 0)
    m.Equation(-x[4] - x[20] <= 0)
    m.Equation(-x[5] - x[20] <= 0)
    m.Equation(-x[6] - x[20] <= 0)
    m.Equation(-x[7] - x[20] <= 0)
    m.Equation(-x[8] - x[20] <= 0)
    m.Equation(-x[9] - x[20] <= 0)
    m.Equation(-x[10] - x[20] <= 0)
    m.Equation(-x[11] - x[20] <= 0)
    m.Equation(-x[12] - x[20] <= 0)
    m.Equation(-x[13] - x[20] <= 0)
    m.Equation(-x[14] - x[20] <= 0)
    m.Equation(-x[15] - x[20] <= 0)
    m.Equation(-x[16] - x[20] <= 0)
    m.Equation(-x[17] - x[20] <= 0)
    m.Equation(-x[18] - x[20] <= 0)
    m.Equation(-x[19] - x[20] <= 0)
    m.Minimize(x[20])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
