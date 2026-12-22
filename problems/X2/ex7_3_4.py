"""ex7_3_4

Set:          X2, MINLPLib
Application:  robust stability analysis of a control system
Type:         NLP, minimize
Solver size:  22 variables (0 integer), 17 equations, 10 slacks
Model:        12 variables, 17 constraints (7 equalities), 29 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; nonlinear constraints
Reference:    6.274634337, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex7_3_4.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=10))
    x += [m.Var(0) for _ in range(3)]
    m.Equation(x[9] + x[8]**4*x[7] - x[8]**2*x[5] == 0)
    m.Equation(x[8]**2*x[6] - x[10] == 0)
    m.Equation(x[9] - 54.387*(x[2]*x[1]) == 0)
    m.Equation(5.544*x[4] + x[10] - 0.2*(1364.67*(x[2]*x[1]) - 147.15*(x[3]*x[2]*x[1])) == 0)
    m.Equation(x[5]
        - 3*(264.896*(x[2]*x[1]) - 9.81*(x[1]**2*x[2]) - 9.81*(x[2]*x[0]*x[1]) - 4.312*(x[2]**2*x[1]) + x[3]*x[4]
        - 9.274*x[4]) == 0)
    m.Equation(x[6] - 7*(x[2]**2*x[3]*x[1]) + 64.918*(x[2]**2*x[1]) - 380.067*(x[2]*x[1]) - 3*(x[4]*x[1])
        - 3*(x[4]*x[0]) == 0)
    m.Equation(x[7] - x[2]**2*x[1]*(7*x[0] + 4*x[1]) == 0)
    m.Equation(-x[0] - x[11] <= -10)
    m.Equation(x[0] - x[11] <= 10)
    m.Equation(x[1] - 0.1*x[11] <= 1)
    m.Equation(-x[1] - 0.1*x[11] <= -1)
    m.Equation(-x[2] - 0.1*x[11] <= -1)
    m.Equation(x[2] - 0.1*x[11] <= 1)
    m.Equation(-x[3] - 0.01*x[11] <= -0.2)
    m.Equation(x[3] - 0.01*x[11] <= 0.2)
    m.Equation(-x[4] - 0.005*x[11] <= -0.05)
    m.Equation(x[4] - 0.005*x[11] <= 0.05)
    m.Minimize(x[11])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
