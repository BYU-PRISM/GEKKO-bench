"""ex14_1_8

Set:          X2, MINLPLib
Application:  system of nonlinear equations, all solutions
Type:         NLP, minimize
Solver size:  7 variables (0 integer), 4 equations, 4 slacks
Model:        3 variables, 4 constraints (0 equalities), 5 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; nonlinear constraints; functions: exp division
Reference:    0.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex14_1_8.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1) for _ in range(2)]
    x.append(m.Var(0))
    m.Equation(m.exp(10*x[0]/(0.01*x[0] + 1))*(0.0476666666666666 - 0.0649999999999999*x[0]) - x[2] - x[0] <= 0)
    m.Equation(x[0] - x[2] - m.exp(10*x[0]/(0.01*x[0] + 1))*(0.0476666666666666 - 0.0649999999999999*x[0]) <= 0)
    m.Equation(m.exp(10*x[1]/(0.01*x[1] + 1))*(0.143 - 0.13*x[0] - 0.195*x[1]) - x[2] + x[0] - 3*x[1] <= 0)
    m.Equation(3*x[1] - x[2] - m.exp(10*x[1]/(0.01*x[1] + 1))*(0.143 - 0.13*x[0] - 0.195*x[1]) - x[0] <= 0)
    m.Minimize(x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
