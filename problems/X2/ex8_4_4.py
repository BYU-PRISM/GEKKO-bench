"""ex8_4_4

Set:          X2, MINLPLib
Application:  parameter estimation in implicit models
Type:         NLP, minimize
Solver size:  17 variables (0 integer), 12 equations, 0 slacks
Model:        17 variables, 12 constraints (12 equalities), 24 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; nonlinear constraints; functions: division powers
Reference:    0.2124598387, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex8_4_4.nl
Also in:      N5/ex8_4_4
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.762250467, lb=0, ub=1))
    x.append(m.Var(1.1261384966, lb=1.1, ub=1.3))
    x.append(m.Var(0.159517864, lb=0, ub=1))
    x.append(m.Var(4.343494264, lb=4, ub=6))
    x.append(m.Var(-4.313466584, lb=-6, ub=-4))
    x.append(m.Var(3.100750712, lb=2, ub=4))
    x.append(m.Var(-2.397724192, lb=-3, ub=-1))
    x.append(m.Var(1.584424234, lb=1, ub=3))
    x.append(m.Var(-1.551894266, lb=-2, ub=0))
    x.append(m.Var(1.199661008, lb=0.5, ub=2.5))
    x.append(m.Var(0.212540694, lb=-1.5, ub=0.5))
    x.append(m.Var(0.334227446, lb=0.2, ub=2.2))
    x.append(m.Var(-0.199578662, lb=-1.2, ub=0.8))
    x.append(m.Var(2.096235254, lb=0.1, ub=2.1))
    x.append(m.Var(0.057466756, lb=-1.1, ub=0.9))
    x.append(m.Var(0.991133039, lb=0, ub=1))
    x.append(m.Var(0.639718759, lb=0, ub=1))
    m.Equation(x[15] - x[3] + x[0]/0.1570795**x[1] == 0)
    m.Equation(x[15] - x[5] + x[0]/0.314159**x[1] == 0)
    m.Equation(x[15] - x[7] + x[0]/0.4712385**x[1] == 0)
    m.Equation(x[15] - x[9] + x[0]/0.628318**x[1] == 0)
    m.Equation(x[15] - x[11] + x[0]/0.7853975**x[1] == 0)
    m.Equation(x[15] - x[13] + x[0]/0.942477**x[1] == 0)
    m.Equation(0.1570795*x[16] - x[4] - x[2]/0.1570795**x[1] == 0)
    m.Equation(0.314159*x[16] - x[6] - x[2]/0.314159**x[1] == 0)
    m.Equation(0.4712385*x[16] - x[8] - x[2]/0.4712385**x[1] == 0)
    m.Equation(0.628318*x[16] - x[10] - x[2]/0.628318**x[1] == 0)
    m.Equation(0.7853975*x[16] - x[12] - x[2]/0.7853975**x[1] == 0)
    m.Equation(0.942477*x[16] - x[14] - x[2]/0.942477**x[1] == 0)
    m.Minimize((x[3] - 5)**2 + (x[4] + 5)**2 + (x[5] - 3)**2 + (x[6] + 2)**2 + (x[7] - 2)**2 + (x[8] + 1)**2
        + (x[9] - 1.5)**2 + (x[10] + 0.5)**2 + (x[11] - 1.2)**2 + (x[12] + 0.2)**2 + (x[13] - 1.1)**2
        + (x[14] + 0.1)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
