"""ex5_3_2

Set:          X2, MINLPLib
Application:  nonsharp separation network design
Type:         NLP, minimize
Solver size:  22 variables (0 integer), 16 equations, 0 slacks
Model:        22 variables, 16 constraints (16 equalities), 39 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    1.864159459, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex5_3_2.nl
Also in:      N5/ex5_3_2
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=300) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=1) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=300) for _ in range(12)]
    m.Equation(0.333*x[10] - x[14] + x[4]*x[8] == 0)
    m.Equation(0.333*x[10] + x[4]*x[9] - x[0]*x[7] == 0)
    m.Equation(0.333*x[10] - x[0]*x[6] == 0)
    m.Equation(-(0.333*x[11]) - x[3]*x[8] == 0)
    m.Equation(0.333*x[11] + x[1]*x[7] - x[3]*x[9] == 0)
    m.Equation(0.333*x[11] - x[19] + x[1]*x[6] == 0)
    m.Equation(0.333*x[12] + x[15] + x[5]*x[8] == 30)
    m.Equation(0.333*x[12] + x[2]*x[7] + x[5]*x[9] == 50)
    m.Equation(0.333*x[12] + x[20] + x[2]*x[6] == 30)
    m.Equation(x[10] + x[11] + x[12] + x[13] == 300)
    m.Equation(x[14] - x[15] - x[16] == 0)
    m.Equation(x[0] - x[1] - x[2] - x[17] == 0)
    m.Equation(x[3] - x[4] - x[5] - x[18] == 0)
    m.Equation(x[19] - x[20] - x[21] == 0)
    m.Equation(x[6] + x[7] == 1)
    m.Equation(x[8] + x[9] == 1)
    m.Minimize(0.01517*x[1] + 0.00432*x[4] + 0.00432*x[10] + 0.01517*x[11] + 0.9979)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
