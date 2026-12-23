"""avgasa

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  LP problem avgas, with pd Hessian and integer variables
Type:         MIQP, minimize
Solver size:  18 variables (8 integer), 10 equations, 10 slacks
Model:        8 variables, 10 constraints (0 equalities), 37 linear or quadratic nonzeros
Features:     convex; pure binary; inequality constraints only
Reference:    -1.5, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       avgasa.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0.5, lb=0, ub=1, integer=integer) for _ in range(8)]
    m.Equation(x[0] + x[1] <= 1)
    m.Equation(x[2] + x[3] <= 1)
    m.Equation(x[4] + x[5] <= 1)
    m.Equation(x[6] + x[7] <= 1)
    m.Equation(x[1] + x[3] + x[5] + x[7] <= 2)
    m.Equation(x[0] + x[2] + x[4] + x[6] <= 2)
    m.Equation(x[6] - 2*x[0] - x[2] <= 0)
    m.Equation(3*x[4] - 5*x[0] - 3*x[2] + x[6] <= 0)
    m.Equation(x[3] - x[1] + 3*x[5] + 5*x[7] <= 0)
    m.Equation(3*x[5] - x[1] + 2*x[7] <= 0)
    m.Minimize(2*x[0]**2 - 2*x[1] - x[2] - 3*x[3] - 2*x[4] - 4*x[5] - 3*x[6] - 5*x[7] + 2*x[1]**2 + 2.5*x[2]**2
        + 1.5*x[3]**2 + 2.5*x[4]**2 + 2*x[5]**2 + 2.5*x[6]**2 + 2.5*x[7]**2 - x[0]*x[1] - 2*(x[1]*x[2])
        - x[2]*x[3] - x[3]*x[4] + 2*(x[4]*x[5]) - x[5]*x[6] - 2*(x[6]*x[7]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
