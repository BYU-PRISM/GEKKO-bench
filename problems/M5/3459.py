"""3459

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         LP, minimize
Solver size:  50 variables (0 integer), 20 equations, 0 slacks
Model:        30 variables, 20 constraints (20 equalities), 212 linear or quadratic nonzeros
Features:     equality constraints only; two-sided rows
Reference:    17.5551485849, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       3459.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(30)]
    r0 = m.Var(3.2694893027942515, lb=3.2694893027942515, ub=6.269489302794252)
    m.Equation(r0 == 3*x[0] + x[3] + 2*x[12] + 2*x[16] + 3*x[19] + 2*x[22] + x[24])
    r1 = m.Var(2.4189127335612373, lb=2.4189127335612373, ub=5.418912733561237)
    m.Equation(r1 == 3*x[0] + 2*x[5] + 2*x[19] + 3*x[20] + 3*x[23] + x[26] + 2*x[27])
    r2 = m.Var(2.825998508615795, lb=2.825998508615795, ub=5.825998508615795)
    m.Equation(r2 == 3*x[0] + 3*x[8] + x[13] + 2*x[14] + 3*x[15] + x[22] + 2*x[24] + 2*x[25] + 3*x[28] + x[29])
    r3 = m.Var(3.397228228804524, lb=3.397228228804524, ub=6.397228228804524)
    m.Equation(r3 == x[0] + 3*x[1] + x[2] + 2*x[4] + 3*x[11] + 3*x[15] + 2*x[20] + 3*x[22] + 3*x[24] + 3*x[25] + 2*x[26]
        + 3*x[28])
    r4 = m.Var(1.1131438974023093, lb=1.1131438974023093, ub=4.11314389740231)
    m.Equation(r4 == 3*x[2] + 2*x[6] + 2*x[7] + x[9] + 2*x[11] + 3*x[12] + 3*x[14] + 2*x[20] + 3*x[22] + 3*x[23] + x[25])
    r5 = m.Var(2.3592446195886985, lb=2.3592446195886985, ub=5.359244619588699)
    m.Equation(r5 == x[1] + 3*x[2] + 2*x[6] + x[9] + 3*x[10] + x[13] + x[14] + 2*x[15] + x[19] + 3*x[25])
    r6 = m.Var(1.0008867988411927, lb=1.0008867988411927, ub=4.000886798841193)
    m.Equation(r6 == 3*x[4] + 2*x[14] + 3*x[17] + 3*x[19] + x[21] + x[22] + 3*x[27] + 3*x[28] + x[29])
    r7 = m.Var(2.9301504880066918, lb=2.9301504880066918, ub=5.930150488006692)
    m.Equation(r7 == x[0] + 2*x[2] + x[3] + 3*x[5] + 2*x[15] + x[16] + 2*x[21] + 3*x[22])
    r8 = m.Var(3.432002660321761, lb=3.432002660321761, ub=6.432002660321761)
    m.Equation(r8 == 2*x[0] + 3*x[4] + 2*x[7] + x[9] + 3*x[18] + 3*x[20] + 2*x[21] + x[28])
    r9 = m.Var(1.3719618402626703, lb=1.3719618402626703, ub=4.371961840262671)
    m.Equation(r9 == 2*x[6] + x[9] + 2*x[11] + 3*x[15] + 3*x[22] + 2*x[24] + 3*x[26] + 3*x[28])
    r10 = m.Var(1.9683776085791869, lb=1.9683776085791869, ub=4.968377608579187)
    m.Equation(r10 == x[3] + 2*x[7] + 3*x[14] + x[20] + x[23] + x[24] + x[26] + 2*x[28] + 3*x[29])
    r11 = m.Var(4.215967284236054, lb=4.215967284236054, ub=7.215967284236054)
    m.Equation(r11 == x[1] + 3*x[5] + 2*x[9] + 2*x[12] + 2*x[14] + x[15] + x[22] + 2*x[24] + 3*x[25])
    r12 = m.Var(4.361126239398391, lb=4.361126239398391, ub=7.361126239398391)
    m.Equation(r12 == 2*x[0] + 3*x[2] + 3*x[10] + 2*x[12] + 2*x[16] + 2*x[19] + 3*x[22] + x[26] + 2*x[28])
    r13 = m.Var(2.5509330170814586, lb=2.5509330170814586, ub=5.550933017081459)
    m.Equation(r13 == 2*x[4] + 2*x[6] + 2*x[8] + 3*x[10] + 3*x[12] + 2*x[16] + 3*x[20] + 3*x[22] + 2*x[26] + x[27] + 2*x[28])
    r14 = m.Var(4.256894922164907, lb=4.256894922164907, ub=7.256894922164907)
    m.Equation(r14 == 2*x[6] + x[10] + 3*x[12] + 2*x[16] + 3*x[19] + x[22])
    r15 = m.Var(2.108561012128571, lb=2.108561012128571, ub=5.108561012128571)
    m.Equation(r15 == 2*x[1] + 3*x[2] + x[3] + x[8] + x[9] + x[13] + 2*x[15] + 3*x[17] + 3*x[26])
    r16 = m.Var(3.8244328892539268, lb=3.8244328892539268, ub=6.824432889253927)
    m.Equation(r16 == x[2] + 2*x[6] + x[10] + 2*x[13] + x[14] + 3*x[19] + x[21] + x[23] + 2*x[24] + x[29])
    r17 = m.Var(3.181826494628458, lb=3.181826494628458, ub=6.181826494628458)
    m.Equation(r17 == 2*x[7] + 3*x[9] + x[13] + 2*x[14] + x[18] + 2*x[20] + x[21])
    r18 = m.Var(2.7603963156106497, lb=2.7603963156106497, ub=5.76039631561065)
    m.Equation(r18 == x[6] + 2*x[7] + 3*x[9] + 3*x[11] + x[16] + 2*x[18] + 2*x[21] + 2*x[24] + 3*x[25] + x[27] + 3*x[29])
    r19 = m.Var(3.6257691046951064, lb=3.6257691046951064, ub=6.625769104695106)
    m.Equation(r19 == 2*x[1] + x[4] + 2*x[6] + 2*x[7] + x[10] + x[11] + 3*x[12] + x[17] + x[19] + 3*x[25] + 3*x[29])
    m.Minimize(2*x[0] + 8*x[1] + 7*x[2] + 5*x[3] + 4*x[4] + 8*x[5] + 4*x[6] + 3*x[7] + 4*x[8] + 7*x[9] + 5*x[10]
        + 7*x[11] + 4*x[12] + 5*x[13] + 3*x[14] + 2*x[15] + 4*x[16] + 4*x[17] + 8*x[18] + 3*x[19]
        + 8*x[20] + 8*x[21] + 2*x[22] + 6*x[23] + 6*x[24] + 8*x[25] + 8*x[26] + 3*x[27] + 5*x[28]
        + 4*x[29])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
