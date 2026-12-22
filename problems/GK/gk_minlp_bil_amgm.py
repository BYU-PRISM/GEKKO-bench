"""gk_minlp_bil_amgm

Set:          GK, Gekko models written for solver development
Application:  bounded bilinear min -x1x2
Type:         QP, minimize
Solver size:  3 variables (0 integer), 1 equation, 1 slack
Model:        2 variables, 1 constraint (0 equalities), 0 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -4.0, optimal (model author (HiGHS or exact value))
Checked:      model equals the source; same answer
Source:       gk_minlp_bil_amgm.apm
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1, lb=1, ub=3) for _ in range(2)]
    m.Equation(x[0] + x[1] <= 4)
    m.Minimize(-(x[0]*x[1]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
