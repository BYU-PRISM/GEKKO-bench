"""case14_ieee__sad

Set:          IQ2, PGLib-OPF, DC power flow
Application:  DC optimal power flow, case14_ieee__sad
Type:         LP, minimize
Solver size:  76 variables (0 integer), 75 equations, 40 slacks
Model:        36 variables, 75 constraints (35 equalities), 188 linear or quadratic nonzeros
Features:     infeasible; fixed variables
Reference:    infeasible (HiGHS 1.16.0 on the source file)
Checked:      model equals the source; infeasible, as the source
Source:       pglib_opf_case14_ieee__sad_dc.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(14)]
    x.append(m.Var(0, lb=0, ub=3.4))
    x.append(m.Var(0, lb=0, ub=0.59))
    x += [m.Param(0) for _ in range(3)]
    x.append(m.Var(0, lb=-4.72, ub=4.72))
    x.append(m.Var(0, lb=-1.28, ub=1.28))
    x.append(m.Var(0, lb=-1.45, ub=1.45))
    x.append(m.Var(0, lb=-1.58, ub=1.58))
    x.append(m.Var(0, lb=-1.61, ub=1.61))
    x.append(m.Var(0, lb=-1.6, ub=1.6))
    x.append(m.Var(0, lb=-6.64, ub=6.64))
    x.append(m.Var(0, lb=-1.41, ub=1.41))
    x.append(m.Var(0, lb=-0.53, ub=0.53))
    x.append(m.Var(0, lb=-1.17, ub=1.17))
    x.append(m.Var(0, lb=-1.34, ub=1.34))
    x.append(m.Var(0, lb=-1.04, ub=1.04))
    x.append(m.Var(0, lb=-2.01, ub=2.01))
    x.append(m.Var(0, lb=-1.67, ub=1.67))
    x.append(m.Var(0, lb=-2.67, ub=2.67))
    x.append(m.Var(0, lb=-3.25, ub=3.25))
    x.append(m.Var(0, lb=-0.99, ub=0.99))
    x.append(m.Var(0, lb=-1.41, ub=1.41))
    x.append(m.Var(0, lb=-0.99, ub=0.99))
    x.append(m.Var(0, lb=-0.76, ub=0.76))
    m.Equation(x[0] == 0)
    m.Equation(15.263086523179553*x[1] - 15.263086523179553*x[0] + x[19] == 0)
    m.Equation(4.234983682334831*x[4] - 4.234983682334831*x[0] + x[20] == 0)
    m.Equation(4.781863151757718*x[2] - 4.781863151757718*x[1] + x[21] == 0)
    m.Equation(5.115838325872083*x[3] - 5.115838325872083*x[1] + x[22] == 0)
    m.Equation(5.193927397969713*x[4] - 5.193927397969713*x[1] + x[23] == 0)
    m.Equation(5.0688169775939205*x[3] - 5.0688169775939205*x[2] + x[24] == 0)
    m.Equation(21.578553981691588*x[4] - 21.578553981691588*x[3] + x[25] == 0)
    m.Equation(4.781943381790359*x[6] - 4.781943381790359*x[3] + x[26] == 0)
    m.Equation(1.7979790715236075*x[8] - 1.7979790715236075*x[3] + x[27] == 0)
    m.Equation(3.967939052456154*x[5] - 3.967939052456154*x[4] + x[28] == 0)
    m.Equation(4.0940743442404415*x[10] - 4.0940743442404415*x[5] + x[29] == 0)
    m.Equation(3.1759639650294003*x[11] - 3.1759639650294003*x[5] + x[30] == 0)
    m.Equation(6.102755448193116*x[12] - 6.102755448193116*x[5] + x[31] == 0)
    m.Equation(5.676979846721544*x[7] - 5.676979846721544*x[6] + x[32] == 0)
    m.Equation(9.09008271975275*x[8] - 9.09008271975275*x[6] + x[33] == 0)
    m.Equation(10.365394127060915*x[9] - 10.365394127060915*x[8] + x[34] == 0)
    m.Equation(3.0290504569306034*x[13] - 3.0290504569306034*x[8] + x[35] == 0)
    m.Equation(4.402943749460521*x[10] - 4.402943749460521*x[9] + x[36] == 0)
    m.Equation(2.251974626172212*x[12] - 2.251974626172212*x[11] + x[37] == 0)
    m.Equation(2.314963475105352*x[13] - 2.314963475105352*x[12] + x[38] == 0)
    m.Equation(x[0] - x[1] >= -0.15026873453400064)
    m.Equation(x[0] - x[1] <= 0.15026873453400064)
    m.Equation(x[0] - x[4] >= -0.15026873453400064)
    m.Equation(x[0] - x[4] <= 0.15026873453400064)
    m.Equation(x[1] - x[2] >= -0.15026873453400064)
    m.Equation(x[1] - x[2] <= 0.15026873453400064)
    m.Equation(x[1] - x[3] >= -0.15026873453400064)
    m.Equation(x[1] - x[3] <= 0.15026873453400064)
    m.Equation(x[1] - x[4] >= -0.15026873453400064)
    m.Equation(x[1] - x[4] <= 0.15026873453400064)
    m.Equation(x[2] - x[3] >= -0.15026873453400064)
    m.Equation(x[2] - x[3] <= 0.15026873453400064)
    m.Equation(x[3] - x[4] >= -0.15026873453400064)
    m.Equation(x[3] - x[4] <= 0.15026873453400064)
    m.Equation(x[3] - x[6] >= -0.15026873453400064)
    m.Equation(x[3] - x[6] <= 0.15026873453400064)
    m.Equation(x[3] - x[8] >= -0.15026873453400064)
    m.Equation(x[3] - x[8] <= 0.15026873453400064)
    m.Equation(x[4] - x[5] >= -0.15026873453400064)
    m.Equation(x[4] - x[5] <= 0.15026873453400064)
    m.Equation(x[5] - x[10] >= -0.15026873453400064)
    m.Equation(x[5] - x[10] <= 0.15026873453400064)
    m.Equation(x[5] - x[11] >= -0.15026873453400064)
    m.Equation(x[5] - x[11] <= 0.15026873453400064)
    m.Equation(x[5] - x[12] >= -0.15026873453400064)
    m.Equation(x[5] - x[12] <= 0.15026873453400064)
    m.Equation(x[6] - x[7] >= -0.15026873453400064)
    m.Equation(x[6] - x[7] <= 0.15026873453400064)
    m.Equation(x[6] - x[8] >= -0.15026873453400064)
    m.Equation(x[6] - x[8] <= 0.15026873453400064)
    m.Equation(x[8] - x[9] >= -0.15026873453400064)
    m.Equation(x[8] - x[9] <= 0.15026873453400064)
    m.Equation(x[8] - x[13] >= -0.15026873453400064)
    m.Equation(x[8] - x[13] <= 0.15026873453400064)
    m.Equation(x[9] - x[10] >= -0.15026873453400064)
    m.Equation(x[9] - x[10] <= 0.15026873453400064)
    m.Equation(x[11] - x[12] >= -0.15026873453400064)
    m.Equation(x[11] - x[12] <= 0.15026873453400064)
    m.Equation(x[12] - x[13] >= -0.15026873453400064)
    m.Equation(x[12] - x[13] <= 0.15026873453400064)
    m.Equation(x[19] - x[14] + x[20] == 0)
    m.Equation(x[21] - x[15] - x[19] + x[22] + x[23] == -0.217)
    m.Equation(x[24] - x[16] - x[21] == -0.9420000000000001)
    m.Equation(x[25] - x[22] - x[24] + x[26] + x[27] == -0.478)
    m.Equation(x[28] - x[20] - x[23] - x[25] == -0.076)
    m.Equation(x[29] - x[17] - x[28] + x[30] + x[31] == -0.11199999999999999)
    m.Equation(x[32] - x[26] + x[33] == 0)
    m.Equation(-x[18] - x[32] == 0)
    m.Equation(x[34] - x[27] - x[33] + x[35] == -0.295)
    m.Equation(x[36] - x[34] == -0.09)
    m.Equation(-x[29] - x[36] == -0.035)
    m.Equation(x[37] - x[30] == -0.061)
    m.Equation(x[38] - x[31] - x[37] == -0.135)
    m.Equation(-x[35] - x[38] == -0.149)
    m.Minimize(792.0951*x[14] + 2326.9494*x[15])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
