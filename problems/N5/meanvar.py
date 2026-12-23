"""meanvar

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  mean-variance portfolio
Type:         QP, minimize
Solver size:  7 variables (0 integer), 2 equations, 0 slacks
Model:        7 variables, 2 constraints (2 equalities), 15 linear or quadratic nonzeros
Features:     convex; equality constraints only; fixed variables
Reference:    5.24339899741, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       meanvar.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1) for _ in range(7)]
    x.append(m.Param(0.115))
    m.Equation(x[7] - 0.1287*x[0] - 0.1096*x[1] - 0.0501*x[2] - 0.1524*x[3] - 0.0763*x[4] - 0.1854*x[5] - 0.062*x[6] == 0)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] == 1)
    m.Minimize(21.09*(x[0]*x[0]) + 10.09*(x[0]*x[1]) + 5.44*(x[0]*x[2]) + 2.65*(x[0]*x[3]) + 6.16*(x[0]*x[4])
        + 11.92*(x[0]*x[5]) + 8.705*(x[0]*x[6]) + 10.09*(x[1]*x[0]) + 35.445*(x[1]*x[1])
        + 10.79*(x[1]*x[2]) + 7.705*(x[1]*x[3]) + 11.62*(x[1]*x[4]) + 11.9*(x[1]*x[5]) + 6.31*(x[1]*x[6])
        + 5.44*(x[2]*x[0]) + 10.79*(x[2]*x[1]) + 12.755*(x[2]*x[2]) + 4.8*(x[2]*x[3]) + 11.315*(x[2]*x[4])
        + 6.61*(x[2]*x[5]) + 2.35*(x[2]*x[6]) + 2.65*(x[3]*x[0]) + 7.705*(x[3]*x[1]) + 4.8*(x[3]*x[2])
        + 11.165*(x[3]*x[3]) + 5.16*(x[3]*x[4]) + 5.23*(x[3]*x[5]) + 0.5*(x[3]*x[6]) + 6.16*(x[4]*x[0])
        + 11.62*(x[4]*x[1]) + 11.315*(x[4]*x[2]) + 5.16*(x[4]*x[3]) + 15.005*(x[4]*x[4])
        + 8.18*(x[4]*x[5]) + 3.6*(x[4]*x[6]) + 11.92*(x[5]*x[0]) + 11.9*(x[5]*x[1]) + 6.61*(x[5]*x[2])
        + 5.23*(x[5]*x[3]) + 8.18*(x[5]*x[4]) + 21.115*(x[5]*x[5]) + 4.95*(x[5]*x[6]) + 8.705*(x[6]*x[0])
        + 6.31*(x[6]*x[1]) + 2.35*(x[6]*x[2]) + 0.5*(x[6]*x[3]) + 3.6*(x[6]*x[4]) + 4.95*(x[6]*x[5])
        + 8.21*(x[6]*x[6]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
