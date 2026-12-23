"""st_qpk2

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  18 variables (0 integer), 12 equations, 12 slacks
Model:        6 variables, 12 constraints (0 equalities), 72 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -12.25, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       st_qpk2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(6)]
    m.Equation(-x[0] - 2*x[1] - 3*x[2] - 4*x[3] - 5*x[4] - 6*x[5] <= 0)
    m.Equation(-(2*x[0]) - 3*x[1] - 4*x[2] - 5*x[3] - 6*x[4] - x[5] <= 0)
    m.Equation(-(3*x[0]) - 4*x[1] - 5*x[2] - 6*x[3] - x[4] - 2*x[5] <= 0)
    m.Equation(-(4*x[0]) - 5*x[1] - 6*x[2] - x[3] - 2*x[4] - 3*x[5] <= 0)
    m.Equation(-(5*x[0]) - 6*x[1] - x[2] - 2*x[3] - 3*x[4] - 4*x[5] <= 0)
    m.Equation(-(6*x[0]) - x[1] - 2*x[2] - 3*x[3] - 4*x[4] - 5*x[5] <= 0)
    m.Equation(x[0] + 2*x[1] + 3*x[2] + 4*x[3] + 5*x[4] + 6*x[5] <= 21)
    m.Equation(2*x[0] + 3*x[1] + 4*x[2] + 5*x[3] + 6*x[4] + x[5] <= 21)
    m.Equation(3*x[0] + 4*x[1] + 5*x[2] + 6*x[3] + x[4] + 2*x[5] <= 21)
    m.Equation(4*x[0] + 5*x[1] + 6*x[2] + x[3] + 2*x[4] + 3*x[5] <= 21)
    m.Equation(5*x[0] + 6*x[1] + x[2] + 2*x[3] + 3*x[4] + 4*x[5] <= 21)
    m.Equation(6*x[0] + x[1] + 2*x[2] + 3*x[3] + 4*x[4] + 5*x[5] <= 21)
    m.Minimize(0.5*(x[0]*x[1]) - x[0]*x[0] + 0.5*(x[1]*x[0]) - x[1]*x[1] + 0.5*(x[1]*x[2]) + 0.5*(x[2]*x[1])
        - x[2]*x[2] + 0.5*(x[2]*x[3]) + 0.5*(x[3]*x[2]) - x[3]*x[3] + 0.5*(x[3]*x[4]) + 0.5*(x[4]*x[3])
        - x[4]*x[4] + 0.5*(x[4]*x[5]) + 0.5*(x[5]*x[4]) - x[5]*x[5])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
