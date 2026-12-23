"""case3_lmbd__api

Set:          IQ2, PGLib-OPF, DC power flow
Application:  DC optimal power flow, case3_lmbd__api
Type:         QP, minimize
Solver size:  14 variables (0 integer), 13 equations, 6 slacks
Model:        8 variables, 13 constraints (7 equalities), 37 linear or quadratic nonzeros
Features:     convex; fixed variables
Reference:    10444.3632803, optimal (HiGHS 1.16.0 on the source file)
Checked:      model equals the source; same answer
Source:       pglib_opf_case3_lmbd__api_dc.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=3.07))
    x.append(m.Var(0, lb=0, ub=2.14))
    x.append(m.Param(0))
    x.append(m.Var(0, lb=-90, ub=90))
    x.append(m.Var(0, lb=-0.5, ub=0.5))
    x.append(m.Var(0, lb=-90, ub=90))
    m.Equation(x[0] == 0)
    m.Equation(1.5953682856223865*x[2] - 1.5953682856223865*x[0] + x[6] == 0)
    m.Equation(1.3318534961154274*x[1] - 1.3318534961154274*x[2] + x[7] == 0)
    m.Equation(1.1086966162579273*x[1] - 1.1086966162579273*x[0] + x[8] == 0)
    m.Equation(x[0] - x[2] >= -0.5235987755982988)
    m.Equation(x[0] - x[2] <= 0.5235987755982988)
    m.Equation(x[2] - x[1] >= -0.5235987755982988)
    m.Equation(x[2] - x[1] <= 0.5235987755982988)
    m.Equation(x[0] - x[1] >= -0.5235987755982988)
    m.Equation(x[0] - x[1] <= 0.5235987755982988)
    m.Equation(x[6] - x[3] + x[8] == -1.4708)
    m.Equation(-x[4] - x[7] - x[8] == -1.4708)
    m.Equation(x[7] - x[5] - x[6] == -1.2703)
    m.Minimize(500*x[3] + 120*x[4] + 1100*x[3]**2 + 850*x[4]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
