"""case5_pjm__sad

Set:          IQ2, PGLib-OPF, DC power flow
Application:  DC optimal power flow, case5_pjm__sad
Type:         LP, minimize
Solver size:  28 variables (0 integer), 24 equations, 12 slacks
Model:        16 variables, 24 constraints (12 equalities), 65 linear or quadratic nonzeros
Features:     infeasible
Reference:    infeasible (HiGHS 1.16.0 on the source file)
Checked:      model equals the source; infeasible, as the source
Source:       pglib_opf_case5_pjm__sad_dc.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=0.4))
    x.append(m.Var(0, lb=0, ub=1.7))
    x.append(m.Var(0, lb=0, ub=5.2))
    x.append(m.Var(0, lb=0, ub=2))
    x.append(m.Var(0, lb=0, ub=6))
    x.append(m.Var(0, lb=-4, ub=4))
    x += [m.Var(0, lb=-4.26, ub=4.26) for _ in range(4)]
    x.append(m.Var(0, lb=-2.4, ub=2.4))
    m.Equation(x[3] == 0)
    m.Equation(35.234840209999646*x[1] - 35.234840209999646*x[0] + x[10] == 0)
    m.Equation(32.56904637832204*x[3] - 32.56904637832204*x[0] + x[11] == 0)
    m.Equation(154.7029702970297*x[4] - 154.7029702970297*x[0] + x[12] == 0)
    m.Equation(91.67583425009167*x[2] - 91.67583425009167*x[1] + x[13] == 0)
    m.Equation(33.33666700003334*x[3] - 33.33666700003334*x[2] + x[14] == 0)
    m.Equation(33.33666700003334*x[4] - 33.33666700003334*x[3] + x[15] == 0)
    m.Equation(x[0] - x[1] >= -0.023241604509734365)
    m.Equation(x[0] - x[1] <= 0.023241604509734365)
    m.Equation(x[0] - x[3] >= -0.023241604509734365)
    m.Equation(x[0] - x[3] <= 0.023241604509734365)
    m.Equation(x[0] - x[4] >= -0.023241604509734365)
    m.Equation(x[0] - x[4] <= 0.023241604509734365)
    m.Equation(x[1] - x[2] >= -0.023241604509734365)
    m.Equation(x[1] - x[2] <= 0.023241604509734365)
    m.Equation(x[2] - x[3] >= -0.023241604509734365)
    m.Equation(x[2] - x[3] <= 0.023241604509734365)
    m.Equation(x[3] - x[4] >= -0.023241604509734365)
    m.Equation(x[3] - x[4] <= 0.023241604509734365)
    m.Equation(x[10] - x[5] - x[6] + x[11] + x[12] == 0)
    m.Equation(x[13] - x[10] == -3)
    m.Equation(x[14] - x[7] - x[13] == -3)
    m.Equation(x[15] - x[8] - x[11] - x[14] == -4)
    m.Equation(-x[9] - x[12] - x[15] == 0)
    m.Minimize(1400*x[5] + 1500*x[6] + 3000*x[7] + 4000*x[8] + 1000*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
