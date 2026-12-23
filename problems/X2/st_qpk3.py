"""st_qpk3

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  33 variables (0 integer), 22 equations, 22 slacks
Model:        11 variables, 22 constraints (0 equalities), 242 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -36.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       st_qpk3.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(11)]
    m.Equation(-x[0] - 2*x[1] - 3*x[2] - 4*x[3] - 5*x[4] - 6*x[5] - 7*x[6] - 8*x[7] - 9*x[8] - 10*x[9] - 11*x[10] <= 0)
    m.Equation(-(2*x[0]) - 3*x[1] - 4*x[2] - 5*x[3] - 6*x[4] - 7*x[5] - 8*x[6] - 9*x[7] - 10*x[8] - 11*x[9] - x[10] <= 0)
    m.Equation(-(3*x[0]) - 4*x[1] - 5*x[2] - 6*x[3] - 7*x[4] - 8*x[5] - 9*x[6] - 10*x[7] - 11*x[8] - x[9] - 2*x[10] <= 0)
    m.Equation(-(4*x[0]) - 5*x[1] - 6*x[2] - 7*x[3] - 8*x[4] - 9*x[5] - 10*x[6] - 11*x[7] - x[8] - 2*x[9] - 3*x[10] <= 0)
    m.Equation(-(5*x[0]) - 6*x[1] - 7*x[2] - 8*x[3] - 9*x[4] - 10*x[5] - 11*x[6] - x[7] - 2*x[8] - 3*x[9] - 4*x[10] <= 0)
    m.Equation(-(6*x[0]) - 7*x[1] - 8*x[2] - 9*x[3] - 10*x[4] - 11*x[5] - x[6] - 2*x[7] - 3*x[8] - 4*x[9] - 5*x[10] <= 0)
    m.Equation(-(7*x[0]) - 8*x[1] - 9*x[2] - 10*x[3] - 11*x[4] - x[5] - 2*x[6] - 3*x[7] - 4*x[8] - 5*x[9] - 6*x[10] <= 0)
    m.Equation(-(8*x[0]) - 9*x[1] - 10*x[2] - 11*x[3] - x[4] - 2*x[5] - 3*x[6] - 4*x[7] - 5*x[8] - 6*x[9] - 7*x[10] <= 0)
    m.Equation(-(9*x[0]) - 10*x[1] - 11*x[2] - x[3] - 2*x[4] - 3*x[5] - 4*x[6] - 5*x[7] - 6*x[8] - 7*x[9] - 8*x[10] <= 0)
    m.Equation(-(10*x[0]) - 11*x[1] - x[2] - 2*x[3] - 3*x[4] - 4*x[5] - 5*x[6] - 6*x[7] - 7*x[8] - 8*x[9] - 9*x[10] <= 0)
    m.Equation(-(11*x[0]) - x[1] - 2*x[2] - 3*x[3] - 4*x[4] - 5*x[5] - 6*x[6] - 7*x[7] - 8*x[8] - 9*x[9] - 10*x[10] <= 0)
    m.Equation(x[0] + 2*x[1] + 3*x[2] + 4*x[3] + 5*x[4] + 6*x[5] + 7*x[6] + 8*x[7] + 9*x[8] + 10*x[9] + 11*x[10] <= 66)
    m.Equation(2*x[0] + 3*x[1] + 4*x[2] + 5*x[3] + 6*x[4] + 7*x[5] + 8*x[6] + 9*x[7] + 10*x[8] + 11*x[9] + x[10] <= 66)
    m.Equation(3*x[0] + 4*x[1] + 5*x[2] + 6*x[3] + 7*x[4] + 8*x[5] + 9*x[6] + 10*x[7] + 11*x[8] + x[9] + 2*x[10] <= 66)
    m.Equation(4*x[0] + 5*x[1] + 6*x[2] + 7*x[3] + 8*x[4] + 9*x[5] + 10*x[6] + 11*x[7] + x[8] + 2*x[9] + 3*x[10] <= 66)
    m.Equation(5*x[0] + 6*x[1] + 7*x[2] + 8*x[3] + 9*x[4] + 10*x[5] + 11*x[6] + x[7] + 2*x[8] + 3*x[9] + 4*x[10] <= 66)
    m.Equation(6*x[0] + 7*x[1] + 8*x[2] + 9*x[3] + 10*x[4] + 11*x[5] + x[6] + 2*x[7] + 3*x[8] + 4*x[9] + 5*x[10] <= 66)
    m.Equation(7*x[0] + 8*x[1] + 9*x[2] + 10*x[3] + 11*x[4] + x[5] + 2*x[6] + 3*x[7] + 4*x[8] + 5*x[9] + 6*x[10] <= 66)
    m.Equation(8*x[0] + 9*x[1] + 10*x[2] + 11*x[3] + x[4] + 2*x[5] + 3*x[6] + 4*x[7] + 5*x[8] + 6*x[9] + 7*x[10] <= 66)
    m.Equation(9*x[0] + 10*x[1] + 11*x[2] + x[3] + 2*x[4] + 3*x[5] + 4*x[6] + 5*x[7] + 6*x[8] + 7*x[9] + 8*x[10] <= 66)
    m.Equation(10*x[0] + 11*x[1] + x[2] + 2*x[3] + 3*x[4] + 4*x[5] + 5*x[6] + 6*x[7] + 7*x[8] + 8*x[9] + 9*x[10] <= 66)
    m.Equation(11*x[0] + x[1] + 2*x[2] + 3*x[3] + 4*x[4] + 5*x[5] + 6*x[6] + 7*x[7] + 8*x[8] + 9*x[9] + 10*x[10] <= 66)
    m.Minimize(0.5*(x[0]*x[1]) - x[0]*x[0] + 0.5*(x[1]*x[0]) - x[1]*x[1] + 0.5*(x[1]*x[2]) + 0.5*(x[2]*x[1])
        - x[2]*x[2] + 0.5*(x[2]*x[3]) + 0.5*(x[3]*x[2]) - x[3]*x[3] + 0.5*(x[3]*x[4]) + 0.5*(x[4]*x[3])
        - x[4]*x[4] + 0.5*(x[4]*x[5]) + 0.5*(x[5]*x[4]) - x[5]*x[5] + 0.5*(x[5]*x[6]) + 0.5*(x[6]*x[5])
        - x[6]*x[6] + 0.5*(x[6]*x[7]) + 0.5*(x[7]*x[6]) - x[7]*x[7] + 0.5*(x[7]*x[8]) + 0.5*(x[8]*x[7])
        - x[8]*x[8] + 0.5*(x[8]*x[9]) + 0.5*(x[9]*x[8]) - x[9]*x[9] + 0.5*(x[9]*x[10]) + 0.5*(x[10]*x[9])
        - x[10]*x[10])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
