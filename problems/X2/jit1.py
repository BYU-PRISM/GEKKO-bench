"""jit1

Set:          X2, MINLPLib
Application:  Design of Just-in-Time Flowshops
Type:         MINLP, minimize
Solver size:  45 variables (4 integer), 32 equations, 20 slacks
Model:        25 variables, 32 constraints (12 equalities), 99 linear or quadratic nonzeros
Features:     convex; mixed integer; functions: division; wide coefficient range (3e+07)
Reference:    173983.33, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       jit1.nl
Also in:      X3/jit1
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0.000252525252525253, lb=0.000252525252525253))
    x.append(m.Var(0.000508388408744281, lb=0.000508388408744281))
    x.append(m.Var(0.000635162601626016, lb=0.000635162601626016))
    x.append(m.Var(0.000636456211812627, lb=0.000636456211812627))
    x.append(m.Var(0.000861450107681263, lb=0.000861450107681263))
    x.append(m.Var(0.000438212094653812, lb=0.000438212094653812))
    x.append(m.Var(0.000433776749566223, lb=0.000433776749566223))
    x.append(m.Var(0.000289184499710815, lb=0.000289184499710815))
    x.append(m.Var(0.000224466891133558, lb=0.000224466891133558))
    x.append(m.Var(0.00033892560582952, lb=0.00033892560582952))
    x.append(m.Var(0.000224014336917563, lb=0.000224014336917563))
    x.append(m.Var(0.000337381916329285, lb=0.000337381916329285))
    x += [m.Var(0) for _ in range(9)]
    x += [m.Var(1, lb=1, integer=integer) for _ in range(4)]
    m.Equation(x[0] - 0.000252525252525253*x[21] == 0)
    m.Equation(x[1] - 0.000508388408744281*x[22] == 0)
    m.Equation(x[2] - 0.000635162601626016*x[23] == 0)
    m.Equation(x[3] - 0.000636456211812627*x[24] == 0)
    m.Equation(x[4] - 0.000861450107681263*x[21] == 0)
    m.Equation(x[5] - 0.000438212094653812*x[22] == 0)
    m.Equation(x[6] - 0.000433776749566223*x[23] == 0)
    m.Equation(x[7] - 0.000289184499710815*x[24] == 0)
    m.Equation(x[8] - 0.000224466891133558*x[21] == 0)
    m.Equation(x[9] - 0.00033892560582952*x[22] == 0)
    m.Equation(x[10] - 0.000224014336917563*x[23] == 0)
    m.Equation(x[11] - 0.000337381916329285*x[24] == 0)
    m.Equation(5000*x[21] + 5500*x[22] + 4000*x[23] + 6000*x[24] <= 6000000)
    m.Equation(60*x[21] + 50*x[22] + 80*x[23] + 40*x[24] <= 3000)
    m.Equation(x[1] - x[0] + x[12] >= 0)
    m.Equation(x[2] - x[1] + x[13] >= 0)
    m.Equation(x[3] - x[2] + x[14] >= 0)
    m.Equation(x[5] - x[4] + x[15] >= 0)
    m.Equation(x[6] - x[5] + x[16] >= 0)
    m.Equation(x[7] - x[6] + x[17] >= 0)
    m.Equation(x[9] - x[8] + x[18] >= 0)
    m.Equation(x[10] - x[9] + x[19] >= 0)
    m.Equation(x[11] - x[10] + x[20] >= 0)
    m.Equation(x[0] - x[1] + x[12] >= 0)
    m.Equation(x[1] - x[2] + x[13] >= 0)
    m.Equation(x[2] - x[3] + x[14] >= 0)
    m.Equation(x[4] - x[5] + x[15] >= 0)
    m.Equation(x[5] - x[6] + x[16] >= 0)
    m.Equation(x[6] - x[7] + x[17] >= 0)
    m.Equation(x[8] - x[9] + x[18] >= 0)
    m.Equation(x[9] - x[10] + x[19] >= 0)
    m.Equation(x[10] - x[11] + x[20] >= 0)
    m.Minimize(6000000*x[12] + 9000000*x[13] + 6000000*x[14] + 9000000*x[15] + 8000000*x[16] + 8000000*x[17]
        + 8000000*x[18] + 10000000*x[19] + 8000000*x[20] + 5000*x[21] + 5500*x[22] + 4000*x[23]
        + 6000*x[24] + 7.5/x[0] + 5.625/x[1] + 11.25/x[2] + 7.5/x[3] + 8.57142857142857/x[4]
        + 7.14285714285714/x[5] + 2.85714285714286/x[6] + 5.71428571428571/x[7] + 8.88888888888889/x[8]
        + 8.88888888888889/x[9] + 8.88888888888889/x[10] + 4.44444444444444/x[11])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
