"""gk_minlp_hybrid4

Set:          GK, Gekko models written for solver development
Application:  hybrid on/off thermal control MINLP
Type:         MIQP, minimize
Solver size:  12 variables (4 integer), 4 equations, 0 slacks
Model:        12 variables, 4 constraints (4 equalities), 0 linear or quadratic nonzeros
Features:     convex; mixed binary; equality constraints only; fixed variables
Reference:    663.95320576, optimal (model author (HiGHS or exact value))
Checked:      model equals the source; same answer
Source:       gk_minlp_hybrid4.apm
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Param(1))
    x.append(m.Param(20))
    x.append(m.Var(20, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=1))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(20, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=1))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(20, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=1))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(20, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=1))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    m.Equation(x[2] - 0.3*x[4] - 0.8*x[1] + 0.1*x[3] == 0)
    m.Equation(x[5] - 0.3*x[7] - 0.8*x[2] + 0.1*x[6] == 0)
    m.Equation(x[8] - 0.3*x[10] - 0.8*x[5] + 0.1*x[9] == 0)
    m.Equation(x[11] - 0.3*x[13] - 0.8*x[8] + 0.1*x[12] == 0)
    m.Minimize(0.5*x[4] + 0.5*x[7] + 0.5*x[10] + 0.5*x[13] - 50*x[2] - 50*x[5] - 50*x[8] - 50*x[11] + 2500*(x[0]*x[0])
        + x[2]*x[2] + 0.01*(x[3]*x[3]) + x[5]*x[5] + 0.01*(x[6]*x[6]) + x[8]*x[8] + 0.01*(x[9]*x[9])
        + x[11]*x[11] + 0.01*(x[12]*x[12]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
