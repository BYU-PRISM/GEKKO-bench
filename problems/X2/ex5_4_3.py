"""ex5_4_3

Set:          X2, MINLPLib
Application:  heat exchanger network design
Type:         NLP, minimize
Solver size:  16 variables (0 integer), 13 equations, 0 slacks
Model:        16 variables, 13 constraints (13 equalities), 24 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints; functions: division powers
Reference:    4845.462005, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex5_4_3.nl
Also in:      N5/ex5_4_3
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=10) for _ in range(4)]
    x += [m.Var(150, lb=150, ub=310) for _ in range(4)]
    x += [m.Var(10, lb=10, ub=350) for _ in range(2)]
    x += [m.Var(10, lb=10, ub=200) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=10) for _ in range(4)]
    m.Equation(150*x[12] + x[7]*x[3] - x[4]*x[0] == 0)
    m.Equation(150*x[14] + x[6]*x[1] - x[5]*x[2] == 0)
    m.Equation(x[0]*x[6] - x[0]*x[4] == 1000)
    m.Equation(x[2]*x[7] - x[2]*x[5] == 600)
    m.Equation(x[12] + x[14] == 10)
    m.Equation(x[3] - x[0] + x[12] == 0)
    m.Equation(x[1] - x[2] + x[14] == 0)
    m.Equation(x[1] - x[0] + x[13] == 0)
    m.Equation(x[3] - x[2] + x[15] == 0)
    m.Equation(x[6] + x[8] == 500)
    m.Equation(x[4] + x[9] == 250)
    m.Equation(x[7] + x[10] == 350)
    m.Equation(x[5] + x[11] == 200)
    m.Minimize(1300*(1000/(0.0333333333333333*(x[8]*x[9]) + 0.166666666666667*x[8] + 0.166666666666667*x[9]))**0.6
        + 1300*(600/(0.0333333333333333*(x[10]*x[11]) + 0.166666666666667*x[10] + 0.166666666666667*x[11]))**0.6)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
