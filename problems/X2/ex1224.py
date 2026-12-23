"""ex1224

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  16 variables (8 integer), 7 equations, 5 slacks
Model:        11 variables, 7 constraints (2 equalities), 24 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; nonlinear constraints; functions: log
Reference:    -0.9434705, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex1224.nl
Also in:      M5/ex1224, X1/ex1224, X2/st_e29
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=0.997))
    x.append(m.Var(0, lb=0, ub=0.9985))
    x.append(m.Var(0, lb=0, ub=0.9988))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    m.Equation(-(2.30258509299405*x[3]) - 1.6094379124341*x[4] - 1.89711998488588*x[5] - m.log(1 - x[0]) == 0)
    m.Equation(-(2.99573227355399*x[6]) - 1.6094379124341*x[7] - 1.89711998488588*x[8] - m.log(1 - x[1]) == 0)
    m.Equation(-(3.91202300542815*x[9]) - 2.81341071676004*x[10] - m.log(1 - x[2]) <= 0)
    m.Equation(-x[3] - x[4] - x[5] <= -1)
    m.Equation(-x[6] - x[7] - x[8] <= -1)
    m.Equation(-x[9] - x[10] <= -1)
    m.Equation(3*x[3] + x[4] + 2*x[5] + 3*x[6] + 2*x[7] + x[8] + 3*x[9] + 2*x[10] <= 10)
    m.Minimize(-(x[0]*x[1]*x[2]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
