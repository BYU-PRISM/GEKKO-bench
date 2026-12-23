"""infeasible-mip0

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  20 variables (6 integer), 11 equations, 11 slacks
Model:        9 variables, 11 constraints (0 equalities), 90 linear or quadratic nonzeros
Features:     infeasible; mixed integer; inequality constraints only
Reference:    infeasible (HiGHS on the source file)
Checked:      model equals the source; infeasible, as the source
Source:       infeasible-mip0.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=-100, integer=integer))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=-100, integer=integer))
    x.append(m.Var(0, lb=-100, ub=100, integer=integer))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=-100))
    x.append(m.Var(0, lb=-100, ub=100, integer=integer))
    x.append(m.Var(0, lb=-100, integer=integer))
    x.append(m.Var(0, lb=-100, ub=100, integer=integer))
    m.Equation(84.47*x[2] - 32.85*x[0] - 78.36*x[1] - 62.73*x[3] + 31.42*x[4] - 13.34*x[5] - 9.9*x[6] - 32.43*x[7]
        - 38.77*x[8] <= -1709.86)
    m.Equation(16.43*x[0] - 58.84*x[1] + 0.72*x[2] - 3.61*x[3] + 12.98*x[4] + 78.61*x[5] - 69.63*x[7] + 56.83*x[8] <= -722.25)
    m.Equation(6.6*x[1] - 90.1*x[0] - 50.95*x[2] + 76.13*x[3] - 43.2*x[4] + 53.18*x[5] + 0.03*x[6] + 86.9*x[7]
        - 79.74*x[8] >= 1751.42)
    m.Equation(10.44*x[0] + 37.56*x[1] + 23.61*x[2] + 47.11*x[3] - 77.87*x[4] + 33.86*x[5] - 48.59*x[6] + 10.32*x[7]
        - 14.8*x[8] >= -1926.56)
    m.Equation(58.39*x[0] - 74.58*x[1] - 44.15*x[2] + 64.18*x[3] - 50.97*x[4] - 82.73*x[5] + 49.34*x[6] - 15.39*x[7]
        - 69.28*x[8] >= -1379.76)
    m.Equation(4.89*x[0] - 29.43*x[1] + 40.96*x[2] + 89.69*x[3] + 50.04*x[4] + 71.53*x[5] - 69.35*x[6] + 26.38*x[7]
        + 57.2*x[8] <= 1821.87)
    m.Equation(37.06*x[1] - 87.93*x[0] + 62.82*x[2] + 79.61*x[3] - 24.33*x[4] + 53.74*x[5] + 14.16*x[6] + 99.07*x[7]
        + 45.24*x[8] <= -1226.87)
    m.Equation(-(66.12*x[7]) >= 0)
    m.Equation(36.27*x[1] + 98.55*x[2] + 90.98*x[7] <= 0)
    m.Equation(40.52*x[0] + 83.78*x[1] - 51.53*x[2] - 62.88*x[3] + 15.27*x[4] - 78.09*x[5] + 76.93*x[6] + 39.7*x[7]
        - 69.92*x[8] <= 23.01)
    m.Equation(342.5*x[0] - 343.22*x[1] - 432.18*x[2] + 189.76*x[3] - 474.84*x[4] + 21.49*x[5] - 448.85*x[6]
        + 100.55*x[7] - 65.59*x[8] <= -68067.1)
    m.Minimize(322.27*x[2] - 23.88*x[1] + 143.71*x[3] + 139.43*x[4] + 346.57*x[6] - 191.68*x[8])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
