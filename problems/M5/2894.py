"""2894

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         QP, minimize
Solver size:  20 variables (0 integer), 15 equations, 15 slacks
Model:        5 variables, 15 constraints (0 equalities), 60 linear or quadratic nonzeros
Features:     convex; inequality constraints only
Reference:    23.6332788823, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       2894.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(5)]
    m.Equation(-(2*x[0]) <= -2.70805020110221)
    m.Equation(-x[0] - x[1] <= -2.99573227355399)
    m.Equation(-x[0] - x[2] <= -2.07944154167984)
    m.Equation(-x[0] - x[3] <= -2.99573227355399)
    m.Equation(-x[0] - x[4] <= -2.30258509299405)
    m.Equation(-(2*x[1]) <= -1.6094379124341)
    m.Equation(-x[1] - x[2] <= -2.83321334405622)
    m.Equation(-x[1] - x[3] <= -1.09861228866811)
    m.Equation(-x[1] - x[4] <= -1.6094379124341)
    m.Equation(-(2*x[2]) <= -1.38629436111989)
    m.Equation(-x[2] - x[3] <= -1.6094379124341)
    m.Equation(-x[2] - x[4] <= -1.6094379124341)
    m.Equation(-(2*x[3]) <= -2.89037175789616)
    m.Equation(-x[3] - x[4] <= -2.89037175789616)
    m.Equation(-(2*x[4]) <= -1.09861228866811)
    m.Minimize(12*x[0]**2 - 52.3261655315363*x[0] - 40.5857349245861*x[1] - 38.0713002868966*x[2]
        - 45.9381039617941*x[3] - 38.0417798577061*x[4] + 4*x[0]*x[1] + 4*x[0]*x[2] + 4*x[0]*x[3]
        + 4*x[0]*x[4] + 12*x[1]**2 + 4*x[1]*x[2] + 4*x[1]*x[3] + 4*x[1]*x[4] + 12*x[2]**2 + 4*x[2]*x[3]
        + 4*x[2]*x[4] + 12*x[3]**2 + 4*x[3]*x[4] + 12*x[4]**2 + 127.274767880806)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
