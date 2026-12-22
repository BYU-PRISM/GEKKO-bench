"""ann_fermentation_exp

Set:          X2, MINLPLib
Application:  Neural Networks
Type:         NLP, minimize
Solver size:  12 variables (0 integer), 9 equations, 0 slacks
Model:        12 variables, 9 constraints (9 equalities), 21 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; nonlinear constraints; functions: exp division
Reference:    -99.93663292, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ann_fermentation_exp.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(100, lb=100, ub=180))
    x.append(m.Var(0))
    x.append(m.Var(1, lb=1, ub=3))
    x.append(m.Var(10, lb=10, ub=60))
    x += [m.Var(0) for _ in range(6)]
    m.Equation(x[9] + 2/(m.exp(2*x[0]) + 1) == 1)
    m.Equation(x[10] + 2/(m.exp(2*x[1]) + 1) == 1)
    m.Equation(0.968637250639063*x[10] - 0.0949474332688833*x[9] + x[11] == 0.002499597315649)
    m.Equation(x[3] - 86.324*x[11] == 92.74)
    m.Equation(x[6] - 0.025*x[2] == -3.5)
    m.Equation(x[7] - x[4] == -2)
    m.Equation(x[8] - 0.04*x[5] == -1.4)
    m.Equation(x[0] - 24.4380718077469*x[6] - 22.0304402344789*x[7] + 147.921509281049*x[8] == 101.235018055261)
    m.Equation(x[1] + 1.48567642304727*x[6] - 0.0532843142008436*x[7] + 0.910590580134437*x[8] == 0.18771256886977)
    m.Minimize(-(91.91176470588235*x[3]/x[2]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
