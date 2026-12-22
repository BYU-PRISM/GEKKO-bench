"""ex14_2_1

Set:          X2, MINLPLib
Application:  homogeneous azeotropes
Type:         NLP, minimize
Solver size:  11 variables (0 integer), 7 equations, 6 slacks
Model:        5 variables, 7 constraints (1 equalities), 10 linear or quadratic nonzeros
Features:     nonconvex; nonlinear constraints; functions: log division
Reference:    3.808775517e-11, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex14_2_1.nl
Also in:      N5/ex14_2_1
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.272, lb=1e-06, ub=1))
    x.append(m.Var(0.465, lb=1e-06, ub=1))
    x.append(m.Var(0.253, lb=1e-06, ub=1))
    x.append(m.Var(54.254, lb=20, ub=80))
    x.append(m.Var(0, lb=0))
    m.Equation(m.log(x[0] + 0.48*x[1] + 0.768*x[2]) - x[4] + x[0]/(x[0] + 0.48*x[1] + 0.768*x[2])
        + 1.55*x[1]/(1.55*x[0] + x[1] + 0.544*x[2]) + 0.566*x[2]/(0.566*x[0] + 0.65*x[1] + x[2])
        + 2787.49800065313/(x[3] + 229.664) <= 10.7545020354713)
    m.Equation(m.log(1.55*x[0] + x[1] + 0.544*x[2]) - x[4] + 0.48*x[0]/(x[0] + 0.48*x[1] + 0.768*x[2])
        + x[1]/(1.55*x[0] + x[1] + 0.544*x[2]) + 0.65*x[2]/(0.566*x[0] + 0.65*x[1] + x[2])
        + 2665.5415812027/(x[3] + 219.726) <= 10.6349978691449)
    m.Equation(m.log(0.566*x[0] + 0.65*x[1] + x[2]) - x[4] + 0.768*x[0]/(x[0] + 0.48*x[1] + 0.768*x[2])
        + 0.544*x[1]/(1.55*x[0] + x[1] + 0.544*x[2]) + x[2]/(0.566*x[0] + 0.65*x[1] + x[2])
        + 3643.31361767678/(x[3] + 239.726) <= 12.9738026256517)
    m.Equation(-x[4] - m.log(x[0] + 0.48*x[1] + 0.768*x[2]) - x[0]/(x[0] + 0.48*x[1] + 0.768*x[2])
        - 1.55*x[1]/(1.55*x[0] + x[1] + 0.544*x[2]) - 0.566*x[2]/(0.566*x[0] + 0.65*x[1] + x[2])
        - 2787.49800065313/(x[3] + 229.664) <= -10.7545020354713)
    m.Equation(-x[4] - m.log(1.55*x[0] + x[1] + 0.544*x[2]) - 0.48*x[0]/(x[0] + 0.48*x[1] + 0.768*x[2])
        - x[1]/(1.55*x[0] + x[1] + 0.544*x[2]) - 0.65*x[2]/(0.566*x[0] + 0.65*x[1] + x[2])
        - 2665.5415812027/(x[3] + 219.726) <= -10.6349978691449)
    m.Equation(-x[4] - m.log(0.566*x[0] + 0.65*x[1] + x[2]) - 0.768*x[0]/(x[0] + 0.48*x[1] + 0.768*x[2])
        - 0.544*x[1]/(1.55*x[0] + x[1] + 0.544*x[2]) - x[2]/(0.566*x[0] + 0.65*x[1] + x[2])
        - 3643.31361767678/(x[3] + 239.726) <= -12.9738026256517)
    m.Equation(x[0] + x[1] + x[2] == 1)
    m.Minimize(x[4])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
