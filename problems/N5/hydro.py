"""hydro

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  hydrothermal power scheduling
Type:         NLP, minimize
Solver size:  36 variables (0 integer), 24 equations, 6 slacks
Model:        30 variables, 24 constraints (18 equalities), 60 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; fixed variables
Reference:    4366944.15491, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hydro.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1000) for _ in range(6)]
    x += [m.Var(150, lb=150, ub=1500) for _ in range(6)]
    x += [m.Var(0, lb=0) for _ in range(12)]
    x.append(m.Param(100000))
    x += [m.Var(60000, lb=60000, ub=120000) for _ in range(6)]
    m.Equation(x[12] - 8e-05*x[0]**2 == 0)
    m.Equation(x[13] - 8e-05*x[1]**2 == 0)
    m.Equation(x[14] - 8e-05*x[2]**2 == 0)
    m.Equation(x[15] - 8e-05*x[3]**2 == 0)
    m.Equation(x[16] - 8e-05*x[4]**2 == 0)
    m.Equation(x[17] - 8e-05*x[5]**2 == 0)
    m.Equation(x[0] + x[6] - x[12] >= 1200)
    m.Equation(x[1] + x[7] - x[13] >= 1500)
    m.Equation(x[2] + x[8] - x[14] >= 1100)
    m.Equation(x[3] + x[9] - x[15] >= 1800)
    m.Equation(x[4] + x[10] - x[16] >= 950)
    m.Equation(x[5] + x[11] - x[17] >= 1300)
    m.Equation(12*x[18] - x[24] + x[25] == 24000)
    m.Equation(12*x[19] - x[25] + x[26] == 24000)
    m.Equation(12*x[20] - x[26] + x[27] == 24000)
    m.Equation(12*x[21] - x[27] + x[28] == 24000)
    m.Equation(12*x[22] - x[28] + x[29] == 24000)
    m.Equation(12*x[23] - x[29] + x[30] == 24000)
    m.Equation(x[18] - 4.97*x[0] == 330)
    m.Equation(x[19] - 4.97*x[1] == 330)
    m.Equation(x[20] - 4.97*x[2] == 330)
    m.Equation(x[21] - 4.97*x[3] == 330)
    m.Equation(x[22] - 4.97*x[4] == 330)
    m.Equation(x[23] - 4.97*x[5] == 330)
    m.Minimize(662.4*x[6] + 662.4*x[7] + 662.4*x[8] + 662.4*x[9] + 662.4*x[10] + 662.4*x[11]
        + 0.13248000000000001*x[6]**2 + 0.13248000000000001*x[7]**2 + 0.13248000000000001*x[8]**2
        + 0.13248000000000001*x[9]**2 + 0.13248000000000001*x[10]**2 + 0.13248000000000001*x[11]**2 + 248400)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
