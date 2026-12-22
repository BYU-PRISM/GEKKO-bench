"""case3_lmbd__api

Set:          IN1, PGLib-OPF, AC power flow
Application:  AC optimal power flow, case3_lmbd__api
Type:         NLP, minimize
Solver size:  32 variables (0 integer), 28 equations, 6 slacks
Model:        23 variables, 28 constraints (22 equalities), 39 linear or quadratic nonzeros
Features:     convexity not established; quadratic constraints; nonlinear constraints; functions:
              trigonometric; two-sided rows; fixed variables
Reference:    11242.0463182, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       pglib_opf_case3_lmbd__api.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(3)]
    x.append(m.Var(0, lb=-90, ub=90))
    x.append(m.Var(0, lb=-0.5, ub=0.5))
    x.append(m.Var(0, lb=-90, ub=90))
    x += [m.Var(1, lb=0.9, ub=1.1) for _ in range(3)]
    x.append(m.Var(0, lb=-90, ub=90))
    x.append(m.Var(0, lb=-0.5, ub=0.5))
    x += [m.Var(0, lb=-90, ub=90) for _ in range(2)]
    x.append(m.Var(0, lb=-0.5, ub=0.5))
    x += [m.Var(0, lb=-90, ub=90) for _ in range(2)]
    x.append(m.Var(0, lb=-0.5, ub=0.5))
    x.append(m.Var(0, lb=-90, ub=90))
    x.append(m.Var(0, lb=0, ub=3.07))
    x.append(m.Var(0, lb=0, ub=2.14))
    x.append(m.Param(0))
    x += [m.Var(0, lb=-10, ub=10) for _ in range(3)]
    m.Equation(x[3] - 0.16725635252492763*x[6]**2 + 0.16725635252492763*(x[6]*x[8]*m.cos(x[0] - x[2]))
        - 1.5953682856223865*(x[6]*x[8]*m.sin(x[0] - x[2])) == 0)
    m.Equation(x[9] - 1.3703682856223864*x[6]**2 + 1.5953682856223865*(x[6]*x[8]*m.cos(x[0] - x[2]))
        + 0.16725635252492763*(x[6]*x[8]*m.sin(x[0] - x[2])) == 0)
    m.Equation(x[12] - 0.16725635252492763*x[8]**2 + 0.16725635252492763*(x[8]*x[6]*m.cos(x[0] - x[2]))
        + 1.5953682856223865*(x[8]*x[6]*m.sin(x[0] - x[2])) == 0)
    m.Equation(x[15] - 1.3703682856223864*x[8]**2 + 1.5953682856223865*(x[8]*x[6]*m.cos(x[0] - x[2]))
        - 0.16725635252492763*(x[8]*x[6]*m.sin(x[0] - x[2])) == 0)
    m.Equation(x[4] - 0.04439511653718091*x[8]**2 + 0.04439511653718091*(x[8]*x[7]*m.cos(x[2] - x[1]))
        - 1.3318534961154274*(x[8]*x[7]*m.sin(x[2] - x[1])) == 0)
    m.Equation(x[10] - 0.9818534961154274*x[8]**2 + 1.3318534961154274*(x[8]*x[7]*m.cos(x[2] - x[1]))
        + 0.04439511653718091*(x[8]*x[7]*m.sin(x[2] - x[1])) == 0)
    m.Equation(x[13] - 0.04439511653718091*x[7]**2 + 0.04439511653718091*(x[7]*x[8]*m.cos(x[2] - x[1]))
        + 1.3318534961154274*(x[7]*x[8]*m.sin(x[2] - x[1])) == 0)
    m.Equation(x[16] - 0.9818534961154274*x[7]**2 + 1.3318534961154274*(x[7]*x[8]*m.cos(x[2] - x[1]))
        - 0.04439511653718091*(x[7]*x[8]*m.sin(x[2] - x[1])) == 0)
    m.Equation(x[5] - 0.05173917542536994*x[6]**2 + 0.05173917542536994*(x[6]*x[7]*m.cos(x[0] - x[1]))
        - 1.1086966162579273*(x[6]*x[7]*m.sin(x[0] - x[1])) == 0)
    m.Equation(x[11] - 0.9586966162579272*x[6]**2 + 1.1086966162579273*(x[6]*x[7]*m.cos(x[0] - x[1]))
        + 0.05173917542536994*(x[6]*x[7]*m.sin(x[0] - x[1])) == 0)
    m.Equation(x[14] - 0.05173917542536994*x[7]**2 + 0.05173917542536994*(x[7]*x[6]*m.cos(x[0] - x[1]))
        + 1.1086966162579273*(x[7]*x[6]*m.sin(x[0] - x[1])) == 0)
    m.Equation(x[17] - 0.9586966162579272*x[7]**2 + 1.1086966162579273*(x[7]*x[6]*m.cos(x[0] - x[1]))
        - 0.05173917542536994*(x[7]*x[6]*m.sin(x[0] - x[1])) == 0)
    m.Equation(x[3]**2 + x[9]**2 <= 8100)
    m.Equation(x[12]**2 + x[15]**2 <= 8100)
    m.Equation(x[4]**2 + x[10]**2 <= 0.25)
    m.Equation(x[13]**2 + x[16]**2 <= 0.25)
    m.Equation(x[5]**2 + x[11]**2 <= 8100)
    m.Equation(x[14]**2 + x[17]**2 <= 8100)
    m.Equation(x[0] == 0)
    r0 = m.Var(0, lb=-0.5235987755982988, ub=0.5235987755982988)
    m.Equation(r0 == x[0] - x[2])
    r1 = m.Var(0, lb=-0.5235987755982988, ub=0.5235987755982988)
    m.Equation(r1 == x[2] - x[1])
    r2 = m.Var(0, lb=-0.5235987755982988, ub=0.5235987755982988)
    m.Equation(r2 == x[0] - x[1])
    m.Equation(x[3] + x[5] - x[18] == -1.4708)
    m.Equation(x[13] + x[14] - x[19] == -1.4708)
    m.Equation(x[4] + x[12] - x[20] == -1.2703)
    m.Equation(x[9] + x[11] - x[21] == -0.4)
    m.Equation(x[16] + x[17] - x[22] == -0.4)
    m.Equation(x[10] + x[15] - x[23] == -0.5)
    m.Minimize(500*x[18] + 120*x[19] + 0.11*(100*x[18])**2 + 0.085*(100*x[19])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
