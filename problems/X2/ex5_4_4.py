"""ex5_4_4

Set:          X2, MINLPLib
Application:  heat exchanger network design
Type:         NLP, minimize
Solver size:  27 variables (0 integer), 19 equations, 0 slacks
Model:        27 variables, 19 constraints (19 equalities), 42 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints; functions: division powers
Reference:    10077.7754, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex5_4_4.nl
Also in:      N5/ex5_4_4
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=45) for _ in range(9)]
    x += [m.Var(100, lb=100, ub=200) for _ in range(6)]
    x += [m.Var(10, lb=10, ub=110) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=45) for _ in range(6)]
    m.Equation(100*x[21] + x[12]*x[4] + x[14]*x[8] - x[9]*x[0] == 0)
    m.Equation(100*x[23] + x[10]*x[1] + x[14]*x[7] - x[11]*x[3] == 0)
    m.Equation(100*x[25] + x[10]*x[2] + x[12]*x[5] - x[13]*x[6] == 0)
    m.Equation(x[0]*x[10] - x[0]*x[9] == 2000)
    m.Equation(x[3]*x[12] - x[3]*x[11] == 1000)
    m.Equation(x[6]*x[14] - x[6]*x[13] == 1500)
    m.Equation(x[21] + x[23] + x[25] == 45)
    m.Equation(x[4] - x[0] + x[8] + x[21] == 0)
    m.Equation(x[1] - x[3] + x[7] + x[23] == 0)
    m.Equation(x[2] + x[5] - x[6] + x[25] == 0)
    m.Equation(x[1] - x[0] + x[2] + x[22] == 0)
    m.Equation(x[4] - x[3] + x[5] + x[24] == 0)
    m.Equation(x[7] - x[6] + x[8] + x[26] == 0)
    m.Equation(x[10] + x[15] == 210)
    m.Equation(x[9] + x[16] == 130)
    m.Equation(x[12] + x[17] == 210)
    m.Equation(x[11] + x[18] == 160)
    m.Equation(x[14] + x[19] == 210)
    m.Equation(x[13] + x[20] == 180)
    m.Minimize(1300*(2000/(0.333333333333333*(x[15]*x[16]) + 0.166666666666667*x[15] + 0.166666666666667*x[16]))**0.6
        + 1300*(1000/(0.666666666666667*(x[17]*x[18]) + 0.166666666666667*x[17] + 0.166666666666667*x[18]))**0.6
        + 1300*(1500/(0.666666666666667*(x[19]*x[20]) + 0.166666666666667*x[19] + 0.166666666666667*x[20]))**0.6)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
