"""batchdes

Set:          X2, MINLPLib
Application:  Batch processing
Type:         MINLP, minimize
Solver size:  32 variables (9 integer), 19 equations, 13 slacks
Model:        19 variables, 19 constraints (6 equalities), 42 linear or quadratic nonzeros
Features:     convex; mixed binary; nonlinear constraints; functions: exp
Reference:    167427.6571, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       batchdes.nl
Also in:      X3/batchdes
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(5.92071476597113, lb=5.40367788220586, ub=6.4377516497364))
    x.append(m.Var(5.31872836380816, lb=4.60517018598809, ub=6.03228654162824))
    x.append(m.Var(1.89711998488588, lb=1.89711998488588, ub=2.99573227355399))
    x.append(m.Var(1.38629436111989, lb=1.38629436111989, ub=2.484906649788))
    x.append(m.Var(6.70502272492805, lb=5.52146091786225, ub=7.82404601085629))
    x.append(m.Var(7.11048783303622, lb=5.52146091786225, ub=7.82404601085629))
    x.append(m.Var(7.30700912709102, lb=5.52146091786225, ub=7.82404601085629))
    x += [m.Var(0, lb=0, ub=1.09861228866811) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    m.Equation(200000*m.exp(x[2] - x[0]) + 150000*m.exp(x[3] - x[1]) <= 6000)
    m.Equation(x[4] - x[0] >= 0.693147180559945)
    m.Equation(x[5] - x[0] >= 1.09861228866811)
    m.Equation(x[6] - x[0] >= 1.38629436111989)
    m.Equation(x[4] - x[1] >= 1.38629436111989)
    m.Equation(x[5] - x[1] >= 1.79175946922805)
    m.Equation(x[6] - x[1] >= 1.09861228866811)
    m.Equation(x[2] + x[7] >= 2.07944154167984)
    m.Equation(x[2] + x[8] >= 2.99573227355399)
    m.Equation(x[2] + x[9] >= 1.38629436111989)
    m.Equation(x[3] + x[7] >= 2.30258509299405)
    m.Equation(x[3] + x[8] >= 2.484906649788)
    m.Equation(x[3] + x[9] >= 1.09861228866811)
    m.Equation(x[7] - 0.693147180559945*x[13] - 1.09861228866811*x[16] == 0)
    m.Equation(x[8] - 0.693147180559945*x[14] - 1.09861228866811*x[17] == 0)
    m.Equation(x[9] - 0.693147180559945*x[15] - 1.09861228866811*x[18] == 0)
    m.Equation(x[10] + x[13] + x[16] == 1)
    m.Equation(x[11] + x[14] + x[17] == 1)
    m.Equation(x[12] + x[15] + x[18] == 1)
    m.Minimize(250*m.exp(0.6*x[4] + x[7]) + 500*m.exp(0.6*x[5] + x[8]) + 340*m.exp(0.6*x[6] + x[9]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
