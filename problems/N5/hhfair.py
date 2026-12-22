"""hhfair

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  household consumption and labor model
Type:         NLP, minimize
Solver size:  33 variables (0 integer), 25 equations, 6 slacks
Model:        27 variables, 25 constraints (19 equalities), 59 linear or quadratic nonzeros
Features:     convexity not established; quadratic constraints; nonlinear constraints; functions: sqrt powers;
              fixed variables
Reference:    -87.1590376167, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hhfair.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(100, lb=100) for _ in range(3)]
    x += [m.Var(400, lb=100, ub=400) for _ in range(3)]
    x += [m.Var(100) for _ in range(3)]
    x += [m.Var(0) for _ in range(3)]
    x += [m.Var(1, lb=0.01) for _ in range(3)]
    x.append(m.Param(1000))
    x += [m.Var(1000) for _ in range(3)]
    x.append(m.Param(100))
    x += [m.Var(0) for _ in range(9)]
    m.Equation(x[12] - 0.01*(0.5*m.sqrt(x[0]) + 0.5*m.sqrt(1004.72366 - x[3] - x[9]))**2 == 0)
    m.Equation(x[13] - 0.01*(0.5*m.sqrt(x[1]) + 0.5*m.sqrt(1004.72366 - x[4] - x[10]))**2 == 0)
    m.Equation(x[14] - 0.01*(0.5*m.sqrt(x[2]) + 0.5*m.sqrt(1004.72366 - x[5] - x[11]))**2 == 0)
    m.Equation(x[9]*(x[6] - 0.255905*x[0]) == 1)
    m.Equation(x[10]*(x[7] - 0.255905*x[1]) == 1)
    m.Equation(x[11]*(x[8] - 0.255905*x[2]) == 1)
    m.Equation(x[26] - x[3] - 0.07*x[16] == 0)
    m.Equation(x[27] - x[4] - 0.07*x[17] == 0)
    m.Equation(x[28] - x[5] - 0.07*x[18] == 0)
    m.Equation(x[23] - 0.2*x[26] == 0)
    m.Equation(x[24] - 0.2*x[27] == 0)
    m.Equation(x[25] - 0.2*x[28] == 0)
    m.Equation(x[0] + x[20] + x[23] - x[26] == 0)
    m.Equation(x[1] + x[21] + x[24] - x[27] == 0)
    m.Equation(x[2] + x[22] + x[25] - x[28] == 0)
    m.Equation(x[15] - x[6] - x[16] + x[19] + x[20] == 0)
    m.Equation(x[6] - x[7] + x[16] - x[17] + x[21] == 0)
    m.Equation(x[7] - x[8] + x[17] - x[18] + x[22] == 0)
    m.Equation(x[8] + x[18] == 1100)
    m.Equation(x[6] - 0.25846405*x[0] >= 0)
    m.Equation(x[7] - 0.25846405*x[1] >= 0)
    m.Equation(x[8] - 0.25846405*x[2] >= 0)
    m.Equation(x[3] + x[9] <= 904.251294)
    m.Equation(x[4] + x[10] <= 904.251294)
    m.Equation(x[5] + x[11] <= 904.251294)
    m.Minimize(-(x[12]*x[13]**0.944*x[14]**0.891136))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
