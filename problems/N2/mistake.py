"""mistake

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  mistake in writing Hock and Schittkowski problem 108
Type:         NLP, minimize
Solver size:  22 variables (0 integer), 13 equations, 13 slacks
Model:        9 variables, 13 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; quadratic constraints
Reference:    -1.00000002008, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       mistake.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(8)]
    x.append(m.Var(1, lb=0))
    m.Equation(-(x[3]*x[3]) - x[2]*x[2] >= -1)
    m.Equation(-(x[5]*x[5]) - x[4]*x[4] >= -1)
    m.Equation(-(x[8]*x[8]) >= -1)
    m.Equation(-((x[1] - x[8])*(x[1] - x[8])) - x[0]*x[0] >= -1)
    m.Equation(-((x[1] - x[5])*(x[1] - x[5])) - (x[0] - x[4])*(x[0] - x[4]) >= -1)
    m.Equation(-((x[1] - x[7])*(x[1] - x[7])) - (x[0] - x[6])*(x[0] - x[6]) >= -1)
    m.Equation(-((x[3] - x[5])*(x[3] - x[5])) - (x[2] - x[4])*(x[2] - x[4]) >= -1)
    m.Equation(-((x[3] - x[7])*(x[3] - x[7])) - (x[2] - x[6])*(x[2] - x[6]) >= -1)
    m.Equation(-(x[7]*x[8]) - x[6]*x[6] >= -1)
    m.Equation(-(x[7]*x[8]) <= 0)
    m.Equation(x[5]*x[6] - x[4]*x[7] <= 0)
    m.Equation(x[1]*x[2] - x[0]*x[3] <= 0)
    m.Equation(x[4]*x[8] >= 0)
    m.Minimize(0.5*(x[1]*x[2]) - 0.5*(x[0]*x[3]) - 0.5*(x[2]*x[8]) + 0.5*(x[4]*x[8]) - 0.5*(x[4]*x[7])
        + 0.5*(x[5]*x[6]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
