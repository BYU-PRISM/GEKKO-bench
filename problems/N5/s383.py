"""s383

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  nonlinear programming test problem
Type:         NLP, minimize
Solver size:  28 variables (0 integer), 15 equations, 14 slacks
Model:        14 variables, 15 constraints (1 equalities), 28 linear or quadratic nonzeros
Features:     convexity not established; functions: division
Reference:    728593.594288, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       s383.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.01, lb=0) for _ in range(14)]
    m.Equation(5.47934*x[0] + 0.83234*x[1] + 0.94749*x[2] + 1.11082*x[3] + 2.64824*x[4] + 1.55868*x[5] + 1.73215*x[6]
        + 3.90896*x[7] + 2.74284*x[8] + 2.60541*x[9] + 5.96184*x[10] + 3.29522*x[11] + 1.83517*x[12]
        + 2.81372*x[13] == 1)
    m.Equation(x[0] <= 0.04)
    m.Equation(x[1] <= 0.04)
    m.Equation(x[2] <= 0.04)
    m.Equation(x[3] <= 0.04)
    m.Equation(x[4] <= 0.04)
    m.Equation(x[5] <= 0.03)
    m.Equation(x[6] <= 0.03)
    m.Equation(x[7] <= 0.03)
    m.Equation(x[8] <= 0.03)
    m.Equation(x[9] <= 0.03)
    m.Equation(x[10] <= 0.03)
    m.Equation(x[11] <= 0.03)
    m.Equation(x[12] <= 0.03)
    m.Equation(x[13] <= 0.03)
    m.Minimize(12842.275/x[0] + 634.25/x[1] + 634.25/x[2] + 634.125/x[3] + 1268/x[4] + 633.875/x[5] + 633.75/x[6]
        + 1267/x[7] + 760.05/x[8] + 633.25/x[9] + 1266.25/x[10] + 632.875/x[11] + 394.46/x[12]
        + 940.838/x[13])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
