"""ex9_2_3

Set:          X2, MINLPLib
Application:  bilevel program written with its optimality conditions
Type:         NLP, minimize
Solver size:  17 variables (0 integer), 15 equations, 1 slack
Model:        16 variables, 15 constraints (14 equalities), 32 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -0.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex9_2_3.nl
Also in:      N5/ex9_2_3
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=200) for _ in range(12)]
    x += [m.Var(-8) for _ in range(2)]
    x.append(m.Var(1, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=50))
    m.Equation(x[0]*x[6] == 0)
    m.Equation(x[1]*x[7] == 0)
    m.Equation(x[2]*x[8] == 0)
    m.Equation(x[3]*x[9] == 0)
    m.Equation(x[4]*x[10] == 0)
    m.Equation(x[5]*x[11] == 0)
    m.Equation(x[12] - 2*x[13] + x[14] + x[15] <= 40)
    m.Equation(x[0] + 2*x[12] - x[14] == -10)
    m.Equation(x[1] + 2*x[13] - x[15] == -10)
    m.Equation(x[2] - x[12] == 10)
    m.Equation(x[3] + x[12] == 20)
    m.Equation(x[4] - x[13] == 10)
    m.Equation(x[5] + x[13] == 20)
    m.Equation(2*x[6] - x[8] + x[9] + 2*x[12] - 2*x[14] == -40)
    m.Equation(2*x[7] - x[10] + x[11] + 2*x[13] - 2*x[15] == -40)
    m.Minimize(2*x[14] - 3*x[12] - 3*x[13] + 2*x[15] - 60)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
