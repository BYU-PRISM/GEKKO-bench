"""ex7_3_3

Set:          X2, MINLPLib
Application:  robust stability analysis of a control system
Type:         NLP, minimize
Solver size:  11 variables (0 integer), 8 equations, 6 slacks
Model:        5 variables, 8 constraints (2 equalities), 16 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    0.8175290489, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex7_3_3.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=10))
    x += [m.Var(0) for _ in range(2)]
    m.Equation(x[3] + 9.625*(x[0]*x[2]) - 4*x[0] - 78*x[2] + 16*(x[1]*x[2]) - x[1] + 16*x[2]**2 == -12)
    m.Equation(16*(x[0]*x[2]) - 8*x[1] - x[3] - 19*x[0] - 24*x[2] == -44)
    m.Equation(x[0] - 0.25*x[4] <= 2.25)
    m.Equation(-x[0] - 0.25*x[4] <= -2.25)
    m.Equation(-x[1] - 0.5*x[4] <= -1.5)
    m.Equation(x[1] - 0.5*x[4] <= 1.5)
    m.Equation(-x[3] - 1.5*x[4] <= -1.5)
    m.Equation(x[3] - 1.5*x[4] <= 1.5)
    m.Minimize(x[4])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
