"""mconcon

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  20 variables (0 integer), 16 equations, 5 slacks
Model:        15 variables, 16 constraints (11 equalities), 26 linear or quadratic nonzeros
Features:     convexity not established; nonlinear constraints; functions: powers; nonsmooth
Reference:    -6230.79556885, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       mconcon.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(965) for _ in range(7)]
    x += [m.Var(100) for _ in range(2)]
    x += [m.Var(-100) for _ in range(2)]
    x += [m.Var(1000) for _ in range(4)]
    m.Equation(x[0]*m.abs(x[0]) - x[1]*m.abs(x[1]) - 0.597053452*(x[7]*m.abs(x[7])**0.8539) == 0)
    m.Equation(x[2]*m.abs(x[2]) - x[3]*m.abs(x[3]) - 0.597053452*(x[8]*m.abs(x[8])**0.8539) == 0)
    m.Equation(x[3]*m.abs(x[3]) - x[4]*m.abs(x[4]) - 0.597053452*(x[9]*m.abs(x[9])**0.8539) == 0)
    m.Equation(x[5]*m.abs(x[5]) - x[6]*m.abs(x[6]) - 0.597053452*(x[10]*m.abs(x[10])**0.8539) == 0)
    m.Equation(x[7] - x[13] == 0)
    m.Equation(x[11] - x[7] == 0)
    m.Equation(x[8] - x[11] == 0)
    m.Equation(x[9] - x[8] == -1000)
    m.Equation(-x[9] - x[12] == 0)
    m.Equation(x[10] + x[12] == 0)
    m.Equation(-x[10] - x[14] == 0)
    m.Equation(x[2] <= 904.73)
    m.Equation(x[4] <= 904.73)
    m.Equation(x[0] <= 914.73)
    m.Equation(x[6] <= 914.73)
    m.Equation(x[14] <= 400)
    m.Minimize(-x[0] - x[1] - x[2] - x[3] - x[4] - x[5] - x[6])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
