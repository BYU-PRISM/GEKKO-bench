"""ex14_1_6

Set:          X2, MINLPLib
Application:  system of nonlinear equations, all solutions
Type:         NLP, minimize
Solver size:  23 variables (0 integer), 15 equations, 14 slacks
Model:        9 variables, 15 constraints (1 equalities), 29 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    0.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex14_1_6.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=-1, ub=1) for _ in range(8)]
    x.append(m.Var(0))
    m.Equation(x[6] - 0.9338*x[3] - x[8] + 0.004731*(x[0]*x[2]) - 0.1238*x[0] - 0.3578*(x[1]*x[2]) - 0.001637*x[1] <= 0.3571)
    m.Equation(0.9338*x[3] - x[6] - x[8] - 0.004731*(x[0]*x[2]) + 0.1238*x[0] + 0.3578*(x[1]*x[2]) + 0.001637*x[1] <= -0.3571)
    m.Equation(0.2238*(x[0]*x[2]) - 0.6734*x[3] - x[6] - x[8] + 0.2638*x[0] + 0.7623*(x[1]*x[2]) - 0.07745*x[1] <= 0.6022)
    m.Equation(0.6734*x[3] + x[6] - x[8] - 0.2238*(x[0]*x[2]) - 0.2638*x[0] - 0.7623*(x[1]*x[2]) + 0.07745*x[1] <= -0.6022)
    m.Equation(0.3578*x[0] + 0.004731*x[1] - x[8] + x[5]*x[7] <= 0)
    m.Equation(-(0.3578*x[0]) - 0.004731*x[1] - x[8] - x[5]*x[7] <= 0)
    m.Equation(x[0]**2 - x[8] + x[1]**2 <= 1)
    m.Equation(-x[8] - x[0]**2 - x[1]**2 <= -1)
    m.Equation(x[2]**2 - x[8] + x[3]**2 <= 1)
    m.Equation(-x[8] - x[2]**2 - x[3]**2 <= -1)
    m.Equation(x[4]**2 - x[8] + x[5]**2 <= 1)
    m.Equation(-x[8] - x[4]**2 - x[5]**2 <= -1)
    m.Equation(x[6]**2 - x[8] + x[7]**2 <= 1)
    m.Equation(-x[8] - x[6]**2 - x[7]**2 <= -1)
    m.Equation(0.2238*x[1] - 0.7623*x[0] == -0.3461)
    m.Minimize(x[8])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
