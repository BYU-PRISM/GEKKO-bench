"""harker

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  spatial oligopoly equilibrium
Type:         NLP, minimize
Solver size:  20 variables (0 integer), 7 equations, 0 slacks
Model:        20 variables, 7 constraints (7 equalities), 60 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only
Reference:    -986.513484332, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       harker.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(14)]
    x += [m.Var(25, lb=0) for _ in range(6)]
    m.Equation(x[14] + x[15] + x[16] - x[17] - x[18] - x[19] == 0)
    m.Equation(x[4] - x[0] - x[1] + x[7] - x[14] + x[17] == 0)
    m.Equation(x[10] - x[2] - x[15] + x[18] == 0)
    m.Equation(x[11] - x[3] - x[16] + x[19] == 0)
    m.Equation(x[0] - x[4] - x[5] - x[6] + x[8] + x[12] == 0)
    m.Equation(x[1] + x[5] - x[7] - x[8] - x[9] + x[13] == 0)
    m.Equation(x[2] + x[3] + x[6] + x[9] - x[10] - x[11] - x[12] - x[13] == 0)
    m.Minimize(x[0] + 2*x[1] + 3*x[2] + x[3] + 2*x[4] + x[5] + x[6] + 3*x[7] + 2*x[8] + x[9] + 2*x[10] + 2*x[11]
        + x[12] + 3*x[13] - 19*x[14] - 27*x[15] - 30*x[16] + x[17] + 2*x[18] + 1.5*x[19] + 0.1*x[14]**2
        + 0.5*x[17]**2 + 0.005*x[15]**2 + 0.4*x[18]**2 + 0.15*x[16]**2 + 0.3*x[19]**2
        + 0.166666666666667*x[0]**3 + 0.0666666666666667*x[1]**3 + 0.1*x[2]**3 + 0.133333333333333*x[3]**3
        + 0.1*x[4]**3 + 0.0333333333333333*x[5]**3 + 0.0333333333333333*x[6]**3
        + 0.166666666666667*x[7]**3 + 0.0666666666666667*x[8]**3 + 0.333333333333333*x[9]**3
        + 0.0833333333333333*x[10]**3 + 0.0666666666666667*x[11]**3 + 0.3*x[12]**3
        + 0.266666666666667*x[13]**3)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
