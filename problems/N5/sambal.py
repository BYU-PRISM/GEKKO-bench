"""sambal

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  social accounting matrix balancing
Type:         QP, minimize
Solver size:  17 variables (0 integer), 10 equations, 0 slacks
Model:        17 variables, 10 constraints (10 equalities), 34 linear or quadratic nonzeros
Features:     convex; equality constraints only
Reference:    3.96821946267, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       sambal.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(15))
    x.append(m.Var(3))
    x.append(m.Var(130))
    x.append(m.Var(80))
    x.append(m.Var(15))
    x.append(m.Var(130))
    x.append(m.Var(20))
    x.append(m.Var(25))
    x.append(m.Var(40))
    x.append(m.Var(55))
    x.append(m.Var(220))
    x.append(m.Var(190))
    x.append(m.Var(105))
    x += [m.Var(0) for _ in range(4)]
    m.Equation(x[10] - x[0] - x[1] - x[2] - x[3] == 0)
    m.Equation(x[15] - x[13] == 0)
    m.Equation(x[16] - x[14] == 0)
    m.Equation(x[11] - x[4] - x[5] - x[6] == 0)
    m.Equation(x[12] - x[7] - x[8] - x[9] == 0)
    m.Equation(x[10] - x[13] - x[14] == 0)
    m.Equation(x[15] - x[0] - x[4] - x[7] == 0)
    m.Equation(x[16] - x[1] - x[5] - x[8] == 0)
    m.Equation(x[11] - x[2] - x[9] == 0)
    m.Equation(x[12] - x[3] - x[6] == 0)
    m.Minimize(0.0666666666666667*(15 - x[0])**2 + 0.333333333333333*(3 - x[1])**2
        + 0.00769230769230769*(130 - x[2])**2 + 0.0125*(80 - x[3])**2 + 0.0666666666666667*(15 - x[4])**2
        + 0.00769230769230769*(130 - x[5])**2 + 0.05*(20 - x[6])**2 + 0.04*(25 - x[7])**2
        + 0.025*(40 - x[8])**2 + 0.0181818181818182*(55 - x[9])**2 + 0.00454545454545455*(220 - x[10])**2
        + 0.00526315789473684*(190 - x[11])**2 + 0.00952380952380952*(105 - x[12])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
