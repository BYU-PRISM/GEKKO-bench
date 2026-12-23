"""spring

Set:          X2, MINLPLib
Application:  Coil Compression String Design
Type:         MINLP, minimize
Solver size:  20 variables (12 integer), 8 equations, 3 slacks
Model:        17 variables, 8 constraints (5 equalities), 29 linear or quadratic nonzeros
Features:     nonconvex; mixed binary and integer; quadratic constraints; nonlinear constraints; functions:
              division
Reference:    0.8462441005, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       spring.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0.414, lb=0.414))
    x.append(m.Var(0.207, lb=0.207))
    x.append(m.Var(1, lb=1, ub=100, integer=integer))
    x.append(m.Var(1.1, lb=1.1))
    x.append(m.Var(0))
    x.append(m.Var(0.00178571428571429, lb=0.00178571428571429, ub=0.02))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    m.Equation(x[3] - x[0]/x[1] == 0)
    m.Equation(x[4] - (4*x[3] - 1)/(4*x[3] - 4) - 0.615/x[3] == 0)
    m.Equation(2546.47908913782*(x[4]*x[3])/x[1]**2 <= 189000)
    m.Equation(x[5] - 6.95652173913044e-07*(x[3]**3*x[2])/x[1] == 0)
    m.Equation(1000*x[5] + (1.05*x[2] + 2.1)*x[1] <= 14)
    m.Equation(x[0] + x[1] <= 3)
    m.Equation(x[1] - 0.207*x[6] - 0.225*x[7] - 0.244*x[8] - 0.263*x[9] - 0.283*x[10] - 0.307*x[11] - 0.331*x[12]
        - 0.362*x[13] - 0.394*x[14] - 0.4375*x[15] - 0.5*x[16] == 0)
    m.Equation(x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13] + x[14] + x[15] + x[16] == 1)
    m.Minimize((0.7853981635*x[2] + 1.570796327)*x[0]*x[1]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
