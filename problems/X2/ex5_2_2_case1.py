"""ex5_2_2_case1

Set:          X2, MINLPLib
Application:  pooling and blending
Type:         NLP, minimize
Solver size:  11 variables (0 integer), 6 equations, 2 slacks
Model:        9 variables, 6 constraints (4 equalities), 22 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -400.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex5_2_2_case1.nl
Also in:      N5/ex5_2_2_case1
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=500) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=500) for _ in range(4)]
    m.Equation(2*x[7] - 2.5*x[3] + x[0]*x[1] <= 0)
    m.Equation(2*x[8] - 1.5*x[4] + x[0]*x[2] <= 0)
    m.Equation(x[0]*x[1] - 3*x[5] - x[6] + x[0]*x[2] == 0)
    m.Equation(x[1] + x[2] - x[5] - x[6] == 0)
    m.Equation(x[3] - x[1] - x[7] == 0)
    m.Equation(x[4] - x[2] - x[8] == 0)
    m.Minimize(6*x[5] - 9*x[3] - 15*x[4] + 16*x[6] + 10*x[7] + 10*x[8])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
