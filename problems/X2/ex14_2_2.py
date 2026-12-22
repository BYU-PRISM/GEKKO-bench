"""ex14_2_2

Set:          X2, MINLPLib
Application:  homogeneous azeotropes
Type:         NLP, minimize
Solver size:  8 variables (0 integer), 5 equations, 4 slacks
Model:        4 variables, 5 constraints (1 equalities), 7 linear or quadratic nonzeros
Features:     nonconvex; nonlinear constraints; functions: log division
Reference:    0.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex14_2_2.nl
Also in:      N5/ex14_2_2
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.624, lb=1e-06, ub=1))
    x.append(m.Var(0.376, lb=1e-06, ub=1))
    x.append(m.Var(58.129, lb=20, ub=80))
    x.append(m.Var(0, lb=0))
    m.Equation(m.log(x[0] + 0.191987347447993*x[1]) - x[3] + x[0]/(x[0] + 0.191987347447993*x[1])
        + 0.315693799947296*x[1]/(0.315693799947296*x[0] + x[1]) + 3643.31361767678/(x[2] + 239.726) <= 12.9738026256517)
    m.Equation(m.log(0.315693799947296*x[0] + x[1]) - x[3] + 0.191987347447993*x[0]/(x[0] + 0.191987347447993*x[1])
        + x[1]/(0.315693799947296*x[0] + x[1]) + 2755.64173589155/(x[2] + 219.161) <= 10.2081676704566)
    m.Equation(-x[3] - m.log(x[0] + 0.191987347447993*x[1]) - x[0]/(x[0] + 0.191987347447993*x[1])
        - 0.315693799947296*x[1]/(0.315693799947296*x[0] + x[1]) - 3643.31361767678/(x[2] + 239.726) <= -12.9738026256517)
    m.Equation(-x[3] - m.log(0.315693799947296*x[0] + x[1]) - 0.191987347447993*x[0]/(x[0] + 0.191987347447993*x[1])
        - x[1]/(0.315693799947296*x[0] + x[1]) - 2755.64173589155/(x[2] + 219.161) <= -10.2081676704566)
    m.Equation(x[0] + x[1] == 1)
    m.Minimize(x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
