"""pool_s_41013

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  54 variables (10 integer), 36 equations, 28 slacks
Model:        26 variables, 36 constraints (8 equalities), 95 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -155.436094386, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41013.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=29.899))
    x.append(m.Var(0, lb=0, ub=26.189))
    x.append(m.Var(0, lb=0, ub=26.325))
    x.append(m.Var(0, lb=0, ub=29.442))
    x.append(m.Var(2.6189999999999998, lb=0.765, ub=4.473))
    x.append(m.Var(3.8885000000000005, lb=3.188, ub=4.589))
    x.append(m.Var(2.1985, lb=0.843, ub=3.554))
    x.append(m.Var(2.6189999999999998, lb=0.765, ub=4.473))
    x.append(m.Var(3.8885000000000005, lb=3.188, ub=4.589))
    x.append(m.Var(2.1985, lb=0.843, ub=3.554))
    x.append(m.Var(0, lb=0, ub=34.653))
    x.append(m.Var(0, lb=0, ub=16.627))
    x.append(m.Var(0, lb=0, ub=33.002))
    x.append(m.Var(0, lb=0, ub=23.043))
    x.append(m.Var(0, lb=0, ub=27.613))
    x.append(m.Var(0, lb=0, ub=24.18))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    m.Equation(4.473*x[11] + 4.205*x[12] + 0.765*x[13] - x[4]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(4.287*x[11] + 3.987*x[12] + 3.188*x[13] - x[5]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(0.843*x[11] + 3.554*x[12] + 0.959*x[13] - x[6]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(1.909*x[10] + 0.765*x[14] - x[7]*x[3] == 0)
    m.Equation(4.589*x[10] + 3.188*x[14] - x[8]*x[3] == 0)
    m.Equation(1.925*x[10] + 0.959*x[14] - x[9]*x[3] == 0)
    m.Equation(x[4]*x[0] - 4.571*x[0] - 2.662*x[15] <= 0)
    m.Equation(0.0860000000000003*x[15] - 4.503*x[0] + x[5]*x[0] <= 0)
    m.Equation(x[6]*x[0] - 2.637*x[0] - 0.712*x[15] <= 0)
    m.Equation(x[4]*x[1] - 1.446*x[1] - 1.446*x[3] + x[7]*x[3] <= 0)
    m.Equation(x[5]*x[1] - 4.233*x[1] - 4.233*x[3] + x[8]*x[3] <= 0)
    m.Equation(x[6]*x[1] - 1.499*x[1] - 1.499*x[3] + x[9]*x[3] <= 0)
    m.Equation(x[4]*x[2] - 2.687*x[2] <= 0)
    m.Equation(x[5]*x[2] - 2.078*x[2] <= 0)
    m.Equation(x[6]*x[2] - 3.078*x[2] <= 0)
    m.Equation(x[10] - 34.653*x[16] <= 0)
    m.Equation(x[11] - 16.627*x[17] <= 0)
    m.Equation(x[12] - 33.002*x[18] <= 0)
    m.Equation(x[13] - 23.043*x[19] <= 0)
    m.Equation(x[14] - 27.613*x[20] <= 0)
    m.Equation(x[0] - 29.899*x[21] <= 0)
    m.Equation(x[1] - 26.189*x[22] <= 0)
    m.Equation(x[2] - 26.325*x[23] <= 0)
    m.Equation(x[3] - 29.442*x[24] <= 0)
    m.Equation(x[15] - 24.18*x[25] <= 0)
    m.Equation(x[10] + x[15] <= 13.023)
    m.Equation(x[11] <= 10.719)
    m.Equation(x[12] <= 16.554)
    m.Equation(x[13] + x[14] <= 14.498)
    m.Equation(x[0] + x[15] <= 33.573)
    m.Equation(x[1] + x[3] <= 28.605)
    m.Equation(x[2] <= 10.001)
    m.Equation(x[11] - x[0] - x[1] - x[2] + x[12] + x[13] == 0)
    m.Equation(x[10] - x[3] + x[14] == 0)
    m.Equation(x[11] + x[12] + x[13] <= 30.656)
    m.Equation(x[10] + x[14] <= 25.901)
    m.Minimize(6.205*x[10] - 9.106*x[0] - 11.47*x[1] - 11.322*x[2] - 11.47*x[3] + 5.287*x[11] + 4.271*x[12]
        + 7.663*x[13] + 7.663*x[14] - 2.901*x[15] + 21.329*x[16] + 11.332*x[17] + 8.362*x[18] + 3.65*x[19]
        + 19.668*x[20] + 14.094*x[21] + 3.828*x[22] + 11.503*x[23] + 8.346*x[24] + 3.85*x[25])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
